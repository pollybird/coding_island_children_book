"""生成《代码岛：小学生零基础Python编程》彩色 PDF。

用法：
    python tools/build_pdf.py

依赖：
    python -m pip install -r requirements.txt

浏览器：默认使用 Playwright 自带的 Chromium，需先执行
    python -m playwright install chromium
Windows 本地未安装 Chromium 时，会自动回退到系统 Microsoft Edge。
输出：
    release/代码岛小学生零基础Python编程.pdf
"""

import glob
import html as htmlmod
import os
import re
import sys
import tempfile
from pathlib import Path

import markdown
import pymupdf
from PIL import Image
from playwright.sync_api import sync_playwright
from pygments.formatters import HtmlFormatter
from pygments.style import Style
from pygments.token import (Comment, Error, Generic, Keyword, Name, Number,
                            Operator, Punctuation, String, Text)

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
TMP = Path(tempfile.gettempdir()) / "coding_island_book_build"
TMP.mkdir(parents=True, exist_ok=True)
RELEASE_IMG = ROOT / "release" / "images"
FINAL = ROOT / "release" / "代码岛小学生零基础Python编程.pdf"
FONT_DIR = ROOT / "fonts"
FINAL.parent.mkdir(parents=True, exist_ok=True)

# 随仓库分发的字体子集：标题用思源黑体，正文用思源宋体，代码用 Ubuntu Mono。
# 用 TrueType 轮廓（TTF），Chromium 打印时会以 Type0 内嵌，文字可搜索；
# CFF 轮廓的 OTF 会被转成 Type3，搜索/复制会出问题。
FONT_FACES = [
    ("Book Serif", 400, "NotoSerifSC-Regular.ttf"),
    ("Book Serif", 700, "NotoSerifSC-Bold.ttf"),
    ("Book Sans", 400, "NotoSansSC-Regular.ttf"),
    ("Book Sans", 700, "NotoSansSC-Bold.ttf"),
    ("Book Mono", 400, "UbuntuMono-Regular.ttf"),
    ("Book Mono", 700, "UbuntuMono-Bold.ttf"),
]


def font_face_css() -> str:
    out = []
    for family, weight, filename in FONT_FACES:
        uri = (FONT_DIR / filename).as_uri()
        out.append(
            '@font-face{font-family:"%s";src:url("%s") format("truetype");'
            "font-weight:%d;font-style:normal;font-display:block;}"
            % (family, uri, weight)
        )
    return "\n".join(out)


# 图片压缩参数：正文截图多为 1920px，保持原分辨率（在 180mm 页面上仍 >300dpi）；
# 仅把超过 2000px 的封面/封底等比缩小，再用 JPEG 有损编码压缩体积。
# 不使用 WebP：EPUB 3.3 才正式支持 WebP，旧版阅读器（如老 Kindle）会显示白图。
MAX_IMG_DIM = 2000
JPEG_QUALITY = 85

# 源图（配图目录）的原始路径，键为带扩展名的文件名，供 embed_images 查找。
SOURCE_IMAGE_MAP = {}
for _p in glob.glob(str(ROOT / "配图" / "**" / "*.png"), recursive=True):
    SOURCE_IMAGE_MAP[os.path.basename(_p)] = Path(_p)
# 压缩后的图片路径映射，由 compress_images() 填充；键同为原始文件名（xxx.png）。
IMAGE_MAP = {}
COVER = ROOT / "配图" / "代码岛封面.png"  # 默认源封面；compress_images() 会换成压缩图


def _has_alpha(im: Image.Image) -> bool:
    return (im.mode in ("RGBA", "LA", "PA")
            or (im.mode == "P" and "transparency" in im.info))


def _compress_one(src: Path, dst: Path) -> None:
    """把一张源图等比缩放到 MAX_IMG_DIM 以内：无透明存 JPEG，有透明存 PNG。"""
    im = Image.open(src)
    alpha = _has_alpha(im)
    im = im.convert("RGBA") if alpha else im.convert("RGB")
    w, h = im.size
    m = max(w, h)
    if m > MAX_IMG_DIM:
        scale = MAX_IMG_DIM / m
        im = im.resize((max(1, round(w * scale)), max(1, round(h * scale))),
                       Image.LANCZOS)
    if alpha:
        im.save(dst, "PNG", optimize=True)
    else:
        im.save(dst, "JPEG", quality=JPEG_QUALITY, optimize=True)


def compress_images() -> dict:
    """把配图目录下的图片压缩到 release/images/，并更新 IMAGE_MAP/COVER。

    无透明的图存 JPEG，有透明的存 PNG（不使用 WebP，兼容旧版 EPUB 阅读器）。
    增量构建：目标文件存在且不旧于源文件时跳过。返回 {原始文件名: 压缩图路径}。
    """
    RELEASE_IMG.mkdir(parents=True, exist_ok=True)
    for stale in RELEASE_IMG.glob("*.webp"):  # 清理旧版 WebP 产物
        stale.unlink(missing_ok=True)
    srcs = []
    for _ext in ("*.png", "*.jpg", "*.jpeg"):
        srcs.extend(glob.glob(str(ROOT / "配图" / "**" / _ext), recursive=True))

    compressed = {}
    for src in srcs:
        srcp = Path(src)
        with Image.open(srcp) as im:
            alpha = _has_alpha(im)
        dst = RELEASE_IMG / (srcp.stem + (".png" if alpha else ".jpg"))
        compressed[srcp.name] = dst
        if dst.exists() and dst.stat().st_mtime >= srcp.stat().st_mtime:
            continue
        try:
            _compress_one(srcp, dst)
        except Exception as e:  # 单张失败不中断整体构建
            print("compress failed:", srcp.name, e)

    global IMAGE_MAP, COVER
    IMAGE_MAP = {name: dst for name, dst in compressed.items() if dst.exists()}
    cover = IMAGE_MAP.get("代码岛封面.png")
    if cover is not None:
        COVER = cover
    return IMAGE_MAP


def _compressed_or_src(src: Path) -> Path:
    """返回压缩后的图片路径（jpg/png）；若不存在则回退到源图。"""
    for ext in (".jpg", ".png"):
        cand = RELEASE_IMG / (src.stem + ext)
        if cand.exists():
            return cand
    return src


def _pymupdf_image_bytes(path: Path) -> bytes:
    """PyMuPDF 可直接嵌入 JPEG/PNG，读取原始字节即可。"""
    return path.read_bytes()


PAGE_W_MM, PAGE_H_MM = 180, 240
MARGIN = {"top": "22mm", "bottom": "18mm", "left": "17mm", "right": "17mm"}

PARTS = [
    ("序章 · 出发前的准备", range(0, 1)),
    ("第一篇 · 让程序开口说话", range(1, 4)),
    ("第二篇 · 让程序会算会想", range(4, 11)),
    ("第三篇 · 让程序学会选择和坚持", range(11, 15)),
    ("第四篇 · 让程序记住一大串东西", range(15, 31)),
    ("第五篇 · 让程序自己管理自己", range(31, 41)),
]


class BookStyle(Style):
    background_color = "#FFF8E6"
    default_style = ""
    styles = {
        Comment: "italic #8A9A9A",
        Comment.Preproc: "noitalic #B5651D",
        Keyword: "bold #C4492D",
        Keyword.Type: "#B5651D",
        Keyword.Constant: "bold #7A5FB8",
        String: "#2E8B74",
        String.Doc: "italic #2E8B74",
        Number: "#7A5FB8",
        Name: "#2A3B42",
        Name.Builtin: "#B5651D",
        Name.Function: "#2C6FB7",
        Name.Class: "bold #2C6FB7",
        Name.Decorator: "#C4492D",
        Name.Variable: "#2A3B42",
        Operator: "#5A6B70",
        Punctuation: "#5A6B70",
        Generic.Deleted: "#C4492D",
        Generic.Inserted: "#2E8B74",
        Error: "#C4492D",
    }


PYG_CSS = HtmlFormatter(style=BookStyle).get_style_defs(".codehilite")

CSS = r"""
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #FFFFFF; }
body {
  font-family: "Book Serif", "Noto Serif SC", "Songti SC", serif;
  font-size: 10.5pt;
  line-height: 1.85;
  color: #2A3B42;
}
@page { size: 180mm 240mm; }
@media print {
  body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
}
a { color: inherit; text-decoration: none; }
p { margin: 0 0 7pt; text-align: justify; orphans: 2; widows: 2; }
ul, ol { margin: 4pt 0 9pt; padding-left: 2em; }
li { margin: 2pt 0; }
strong { color: #173F4A; }
em { color: #2A3B42; }

/* 标题统一用思源黑体 */
h1, h2, h3, h4,
.tp-title, .tp-subtitle, .tp-kicker,
.toc-title, .toc-group, .part, .badge, .answer-label, th {
  font-family: "Book Sans", "Noto Sans SC", sans-serif;
}

/* 标题页 */
.titlepage {
  height: 196mm;
  display: flex;
  align-items: center;
  justify-content: center;
  page-break-after: always;
  break-after: page;
}
.tp-card {
  width: 100%;
  background: #FFF8E6;
  border: 2.2pt solid #243A42;
  border-radius: 16pt;
  padding: 24mm 14mm 20mm;
  text-align: center;
}
.tp-kicker { font-size: 10pt; letter-spacing: .28em; color: #E56B4A; font-weight: 700; }
.tp-title { font-size: 58pt; line-height: 1.15; color: #1B4A55; margin: 8pt 0 0; letter-spacing: .06em; }
.tp-subtitle { font-size: 25pt; font-weight: 700; color: #E56B4A; margin-top: 4pt; }
.tp-rule { width: 62mm; height: 4.5pt; background: #FFD84D; border-radius: 3pt; margin: 14pt auto; }
.tp-desc { font-size: 11.5pt; color: #3A4F57; margin: 0 0 10mm; text-align: center; }
.tp-dots { display: flex; justify-content: center; gap: 5mm; margin: 8mm 0 10mm; }
.tp-dots span { width: 4.2mm; height: 4.2mm; border-radius: 50%; display: inline-block; }
.tp-author { font-size: 15pt; font-weight: 700; color: #1B4A55; }
.tp-license { font-size: 8.5pt; color: #7C8A8E; margin-top: 5mm; }

/* 编著信息页 */
.credits-page {
  height: 196mm;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  page-break-before: always;
  break-before: page;
}
.credits-page h1 {
  font-size: 24pt;
  color: #1B4A55;
  letter-spacing: .12em;
  margin: 0 0 16pt;
}
.credits-page p {
  font-size: 12pt;
  line-height: 2.15;
  color: #2A3B42;
  margin: 0 0 6pt;
  text-align: center;
}
.credits-page strong { color: #D9633F; }

/* 目录 */
.toc { page-break-before: always; break-before: page; }
.toc-title { font-size: 30pt; color: #1B4A55; margin: 0 0 4pt; letter-spacing: .1em; }
.toc-rule { width: 34mm; height: 4pt; background: #E56B4A; border-radius: 2pt; margin: 0 0 14pt; }
.toc-group {
  margin: 6pt 0 1pt;
  font-size: 9.5pt;
  font-weight: 700;
  color: #E56B4A;
  letter-spacing: .1em;
}
.toc-item { display: flex; align-items: flex-end; gap: 4pt; font-size: 10.5pt; line-height: 1.78; }
.toc-text { flex: 0 1 auto; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.toc-dots { flex: 1; border-bottom: 1pt dotted #D8CDB8; margin-bottom: 4pt; min-width: 10pt; }
.toc-page { width: 3.2em; text-align: right; color: #E56B4A; font-weight: 700; font-variant-numeric: tabular-nums; }

/* 章节 */
.chapter { page-break-before: always; break-before: page; }
.chapter-head {
  margin: 0 0 16pt;
  padding-bottom: 11pt;
  border-bottom: 2.4pt solid #FFD84D;
}
.part { font-size: 9.5pt; font-weight: 700; color: #E56B4A; letter-spacing: .12em; margin-bottom: 8pt; }
.badge {
  display: inline-block;
  background: #E56B4A;
  color: #FFFFFF;
  font-size: 11pt;
  font-weight: 700;
  padding: 3pt 12pt;
  border-radius: 999pt;
  margin-bottom: 7pt;
  letter-spacing: .05em;
}
.badge.mint { background: #2E8B74; }
.chapter-head h1 {
  font-size: 26pt;
  line-height: 1.32;
  color: #1B4A55;
  margin: 0;
  letter-spacing: .01em;
}
h2 {
  font-size: 15pt;
  color: #D9633F;
  margin: 18pt 0 8pt;
  padding-left: 9pt;
  border-left: 4pt solid #FFD84D;
  line-height: 1.45;
  page-break-after: avoid;
  break-after: avoid;
}
h3 {
  font-size: 12.5pt;
  color: #237A67;
  margin: 13pt 0 6pt;
  page-break-after: avoid;
  break-after: avoid;
}
h4 { font-size: 11pt; color: #1B4A55; margin: 10pt 0 5pt; }

/* 序：正文首行缩进两字，末尾署名右对齐 */
#front-xu p { text-indent: 2em; }
#front-xu p:last-child { text-align: right; text-indent: 0; }

/* 提示框 */
blockquote {
  margin: 8pt 0 12pt;
  padding: 7pt 10pt;
  background: #EFF8FC;
  border-left: 4pt solid #6EC1E4;
  border-radius: 0 7pt 7pt 0;
  color: #31525E;
}
blockquote p:last-child { margin-bottom: 0; }

/* 参考答案 */
.answer {
  background: #F1FAF6;
  border: 1pt dashed #6FC3A8;
  border-radius: 9pt;
  padding: 8pt 10pt 4pt;
  margin: 6pt 0 13pt;
}
.answer-label {
  display: inline-block;
  background: #2E8B74;
  color: #FFFFFF;
  font-size: 8.5pt;
  font-weight: 700;
  padding: 2pt 10pt;
  border-radius: 999pt;
  margin: 0 0 6pt;
}

/* 代码 */
code {
  font-family: "Book Mono", "Ubuntu Mono", "Book Sans", "Noto Sans SC", monospace;
  font-size: 9.2pt;
  background: #FFF1C9;
  color: #B34A2C;
  padding: 0 2.5pt;
  border-radius: 3pt;
  overflow-wrap: anywhere;
}
pre {
  font-family: "Book Mono", "Ubuntu Mono", "Book Sans", "Noto Sans SC", monospace;
  font-size: 9pt;
  line-height: 1.55;
  color: #33505A;
  background: #F2F8FA;
  border-left: 4pt solid #8FC7DB;
  border-radius: 7pt;
  padding: 8pt 10pt;
  margin: 8pt 0 12pt;
  white-space: pre-wrap;
  word-break: break-word;
  overflow-wrap: anywhere;
  tab-size: 4;
}
pre code { background: none; color: inherit; padding: 0; font-size: 9pt; }
.codehilite {
  background: #FFF8E6;
  border-left: 4pt solid #F4B942;
  border-radius: 7pt;
  padding: 8pt 10pt;
  margin: 8pt 0 12pt;
}
.codehilite pre {
  background: transparent;
  border: 0;
  border-radius: 0;
  padding: 0;
  margin: 0;
}
.codehilite .err { border: none !important; }

/* 表格 */
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 9pt;
  margin: 8pt 0 12pt;
  page-break-inside: auto;
  break-inside: auto;
}
thead { display: table-header-group; }
th {
  background: #FFE6A0;
  color: #253A42;
  font-weight: 700;
  padding: 5pt 6pt;
  border: 0.6pt solid #E6D6B8;
  text-align: left;
}
td {
  padding: 4.5pt 6pt;
  border: 0.6pt solid #E6D6B8;
  vertical-align: top;
}
tbody tr:nth-child(even) { background: #FDF9EE; }
tr { page-break-inside: avoid; break-inside: avoid; }
th:first-child { white-space: nowrap; }
table code { font-size: 8.4pt; }

hr { border: 0; height: 1pt; background: #E8DDC8; margin: 14pt 0; }
.keep { page-break-inside: avoid; break-inside: avoid; }

/* 正文插图 */
figure.book-fig {
  margin: 5pt 0 9pt;
  text-align: center;
  page-break-inside: avoid;
  break-inside: avoid;
}
figure.book-fig img {
  max-width: 90%;
  max-height: 110mm;
  border: 1pt solid #E6DCC6;
  border-radius: 7pt;
}
figure.book-fig figcaption {
  font-size: 8.6pt;
  color: #7C8A8E;
  line-height: 1.6;
  margin-top: 3pt;
  padding: 0 4mm;
}
figure.book-fig figcaption code { font-size: 8.2pt; }
figure.book-fig.map-fig img { max-width: 75%; }
figure.book-fig.pair img { max-width: 75%; }
"""

# 页眉：Chromium 的页眉模板读不到 @font-face，中文和空格会回退到系统字体。
# 因此关闭原生页眉，改为在页面生成后用 PyMuPDF 按随书字体绘制。
HEADER_LEFT = "代码岛：小学生零基础Python编程"
HEADER_RIGHT = "凤城老人 著"
HEADER_SIZE = 7.5
HEADER_COLOR = (0.717, 0.667, 0.576)  # #B7AA93
HEADER_BASELINE = 23.2


def collect():
    lessons = []
    for p in glob.glob(str(ROOT / "docs" / "第*讲*.md")):
        m = re.search(r"第(\d+)讲", os.path.basename(p))
        if m:
            lessons.append((int(m.group(1)), Path(p)))
    lessons.sort()
    apps = []
    for letter in "ABCDE":
        fs = glob.glob(str(ROOT / "docs" / ("附录%s*.md" % letter)))
        if fs:
            apps.append((letter, Path(fs[0])))
    return (Path(ROOT / "docs" / "前言 写给准备登岛的你.md"), lessons, apps,
            Path(ROOT / "docs" / "编著信息.md"),
            Path(ROOT / "docs" / "序 为什么会有这本书.md"))


def parse_file(path, kind):
    text = path.read_text(encoding="utf-8")
    if text.startswith("\ufeff"):
        text = text[1:]
    lines = text.splitlines()
    h1 = ""
    h1_index = 0
    for i, line in enumerate(lines):
        if line.startswith("# "):
            h1 = line[2:].strip()
            h1_index = i
            break
    body_md = "\n".join(lines[:h1_index] + lines[h1_index + 1:])

    if h1.startswith("编著信息"):
        badge, title = "本书信息", "编著信息"
        key = "front-credits"
        kind2 = "credits"
    elif h1 == "序" or h1.startswith("序 "):
        badge, title = "序", (h1[1:].strip() or "序")
        key = "front-xu"
        kind2 = "xu"
    elif h1.startswith("前言"):
        badge, title = "前言", h1[2:].strip()
        key = "preface"
        kind2 = "preface"
    elif h1 == "参考答案":
        badge, title = "答案", "参考答案"
        key = "ch-answers"
        kind2 = "answers"
    elif re.match(r"^第(\d+)讲", h1):
        m = re.match(r"^第(\d+)讲\s*(.*)$", h1)
        badge = "第%s讲" % m.group(1)
        title = m.group(2).strip()
        key = "ch-%s" % m.group(1)
        kind2 = "lesson"
    else:
        m = re.match(r"^附录\s*([A-E])\s*(.*)$", h1)
        if not m:
            raise ValueError("无法识别标题：" + h1)
        badge = "附录 %s" % m.group(1)
        title = m.group(2).strip()
        key = "ch-app-%s" % m.group(1)
        kind2 = "appendix"

    title = title.replace("`", "")
    return {
        "key": key, "kind": kind2, "badge": badge, "title": title,
        "toc_title": (badge + " " + title).strip(),
        "body_md": body_md,
    }


def inline_fmt(s):
    s = htmlmod.escape(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return s


def embed_images(md_text):
    out = []
    missing = []
    for line in md_text.splitlines():
        # Markdown 网页用的图片链接，PDF 由下面的配图说明统一生成，跳过避免重复
        if re.match(r"^!\[.*\]\(.*\)\s*$", line):
            continue
        m = re.match(r"^>\s*(?:🖼️\s*)?\*\*(配图|运行截图)\*\*：(.*)$", line)
        if not m:
            out.append(line)
            continue
        rest = m.group(2)
        ms = list(re.finditer(r"`([^`]+\.png)`", rest))
        if not ms:
            out.append(line)
            continue
        figs = []
        for i, mm in enumerate(ms):
            name = mm.group(1)
            end = ms[i + 1].start() if i + 1 < len(ms) else len(rest)
            tail = rest[mm.end():end].strip()
            tail = re.sub(r"^（[^）]*）", "", tail).strip()
            tail = tail.strip(" \u3000—－-；;。")
            path = IMAGE_MAP.get(name)
            if not path:
                missing.append(name)
                continue
            cap = tail or Path(name).stem
            cls = "book-fig map-fig" if "地图" in name else "book-fig"
            figs.append(
                '<figure class="%s"><img src="%s" alt="%s">'
                "<figcaption>%s</figcaption></figure>"
                % (cls, path.as_uri(), htmlmod.escape(name), inline_fmt(cap))
            )
        if figs:
            # 一条图注含多张图时，整体略缩小，避免第二张被挤到下一页而在页尾留下大片空白
            if len(figs) > 1:
                figs = [f.replace('class="book-fig', 'class="book-fig pair', 1) for f in figs]
            out.append("")
            out.extend(figs)
            out.append("")
        else:
            out.append(line)
    if missing:
        print("MISSING IMAGES:", sorted(set(missing)))
    return "\n".join(out)


def preprocess(md_text):
    md_text = embed_images(md_text)
    md_text = re.sub(
        r"<details>\s*<summary>(.*?)</summary>",
        r'<div class="answer" markdown="1">\n\n<p class="answer-label">\1</p>\n\n',
        md_text,
    )
    md_text = md_text.replace("</details>", "\n\n</div>\n")
    return md_text


def md_to_html(md_text):
    md = markdown.Markdown(
        extensions=["extra", "sane_lists", "codehilite"],
        extension_configs={"codehilite": {"guess_lang": False,
                                          "css_class": "codehilite",
                                          "linenums": False}},
    )
    return md.convert(preprocess(md_text))


def build_sections():
    preface_path, lessons, apps, credits_path, xu_path = collect()
    sections = []
    if credits_path.exists():
        sec = parse_file(credits_path, "credits")
        sec["part"] = ""
        sections.append(sec)
    if xu_path.exists():
        sec = parse_file(xu_path, "xu")
        sec["part"] = "写在前面"
        sections.append(sec)
    pre = parse_file(preface_path, "preface")
    pre["part"] = "写在前面"
    sections.append(pre)
    for n, p in lessons:
        sec = parse_file(p, "lesson")
        sec["num"] = n
        for label, rng in PARTS:
            if n in rng:
                sec["part"] = label
                break
        sections.append(sec)
    for letter, p in apps:
        sec = parse_file(p, "appendix")
        sec["part"] = "附录"
        sections.append(sec)
    answers_path = ROOT / "docs" / "参考答案.md"
    if answers_path.exists():
        sec = parse_file(answers_path, "answers")
        sec["part"] = "书末"
        sec["toc_title"] = "参考答案"
        sections.append(sec)
    for sec in sections:
        sec["html"] = md_to_html(sec["body_md"])
    return sections


def toc_html(sections, page_map):
    out = ['<section class="toc"><h1 class="toc-title">目录</h1><div class="toc-rule"></div>']
    # 正文从"前言"开始重新计为第 1 页
    body_start = page_map.get("preface", 0) if page_map else 0

    def link(sec, page):
        return ('<a class="toc-item" href="#%s"><span class="toc-text">%s</span>'
                '<span class="toc-dots"></span><span class="toc-page">%s</span></a>'
                % (sec["key"], htmlmod.escape(sec["toc_title"]), page))

    def item(sec):
        page = (str(page_map.get(sec["key"], 0) - body_start + 1)
                if page_map else "000")
        return link(sec, page)

    for s in sections:
        if s["kind"] == "preface":
            out.append(item(s))
    lessons = [s for s in sections if s["kind"] == "lesson"]
    apps = [s for s in sections if s["kind"] == "appendix"]
    for label, rng in PARTS:
        out.append('<div class="toc-group">%s</div>' % htmlmod.escape(label))
        for s in lessons:
            if s["num"] in rng:
                out.append(item(s))
    out.append('<div class="toc-group">附录</div>')
    for s in apps:
        out.append(item(s))
    answers = [s for s in sections if s["kind"] == "answers"]
    for s in answers:
        out.append(item(s))
    out.append("</section>")
    return "\n".join(out)


def chapter_html(sec):
    badge_cls = ("badge mint" if sec["kind"] in
                 ("preface", "appendix", "answers", "xu", "credits") else "badge")
    return (
        '<section class="chapter" id="%s">'
        '<header class="chapter-head">'
        '<div class="part">%s</div>'
        '<div class="%s">%s</div>'
        '<h1>%s</h1>'
        "</header>%s</section>"
    ) % (sec["key"], htmlmod.escape(sec["part"]), badge_cls,
         htmlmod.escape(sec["badge"]), htmlmod.escape(sec["title"]), sec["html"])


def credits_html(sec):
    return ('<section class="credits-page" id="%s"><h1>%s</h1>%s</section>'
            % (sec["key"], htmlmod.escape(sec["title"]), sec["html"]))


def titlepage_html():
    dots = "".join('<span style="background:%s"></span>' % c
                   for c in ["#FFD84D", "#F47B5A", "#7FD1B9", "#6EC1E4", "#B7A8E8"])
    return (
        '<section class="titlepage"><div class="tp-card">'
        '<div class="tp-kicker">写给 8—12 岁</div>'
        '<div class="tp-title">代码岛</div>'
        '<div class="tp-subtitle">小学生零基础Python编程</div>'
        '<div class="tp-rule"></div>'
        '<p class="tp-desc">从第一行代码，到自己的毕业小游戏</p>'
        '<div class="tp-dots">%s</div>'
        '<div class="tp-author">凤城老人 著</div>'
        '<div class="tp-license">知识共享署名 4.0 国际许可协议（CC BY 4.0）</div>'
        "</div></section>" % dots
    )


def build_html(sections, page_map):
    front = [s for s in sections if s["kind"] in ("credits", "xu")]
    rest = [s for s in sections if s["kind"] not in ("credits", "xu")]
    parts = [
        "<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'>",
        "<title>代码岛：小学生零基础Python编程</title>",
        "<style>%s\n%s\n%s</style></head><body>" % (font_face_css(), CSS, PYG_CSS),
        titlepage_html(),
    ]
    for sec in front:
        parts.append(credits_html(sec) if sec["kind"] == "credits"
                     else chapter_html(sec))
    parts.append(toc_html(sections, page_map))
    for sec in rest:
        parts.append(chapter_html(sec))
    parts.append("</body></html>")
    return "\n".join(parts)


def launch_browser(p):
    """优先使用 Playwright 自带 Chromium（Linux/CI 可用），失败再回退到系统 Edge。"""
    try:
        return p.chromium.launch()
    except Exception as exc:
        try:
            return p.chromium.launch(channel="msedge")
        except Exception:
            raise RuntimeError(
                "无法启动浏览器。请先执行 `python -m playwright install chromium`；"
                "Windows 本地也可安装 Microsoft Edge 后重试。"
            ) from exc


def render_pdf(html_text, out_pdf, fig_caps=None):
    html_path = TMP / "book.html"
    html_path.write_text(html_text, encoding="utf-8")
    uri = html_path.as_uri()
    with sync_playwright() as p:
        browser = launch_browser(p)
        page = browser.new_page()
        page.goto(uri, wait_until="load", timeout=120000)
        page.emulate_media(media="print")
        page.evaluate("async () => { await document.fonts.ready; }")
        page.wait_for_timeout(800)
        # 按页面剩余空间自适应微缩的大图：fig_caps 为 {图片序号: 最大高度mm}
        page.evaluate(
            """(caps) => {
                const figs = [...document.querySelectorAll('figure.book-fig')];
                figs.forEach((f, i) => {
                    const mm = caps[String(i)];
                    if (mm) {
                        const img = f.querySelector('img');
                        if (img) { img.style.maxHeight = mm + 'mm'; }
                    }
                });
            }""",
            {str(k): v for k, v in (fig_caps or {}).items()},
        )
        page.pdf(
            path=str(out_pdf),
            width="%dmm" % PAGE_W_MM,
            height="%dmm" % PAGE_H_MM,
            margin=MARGIN,
            print_background=True,
        )
        browser.close()


def section_pages(pdf_path, expected):
    doc = pymupdf.open(pdf_path)
    found = []
    for i, page in enumerate(doc):
        if i < 2:
            continue
        data = page.get_text("dict")
        big = []
        for block in data.get("blocks", []):
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    if span.get("size", 0) >= 20 and span.get("text", "").strip():
                        big.append(span["text"].strip())
        if big:
            text = "".join(big)
            if text.strip() == "目录":  # 目录页不参与章节起始页映射
                continue
            found.append((i + 1, text[:60]))
    print("big pages:", len(found), "expected:", expected)
    for p, t in found[:8]:
        print("  page", p, t)
    if len(found) != expected:
        for p, t in found:
            print("  ALL", p, t)
        raise RuntimeError("章节起始页数量不匹配")
    return {i: p for i, (p, _) in enumerate(found)}


def to_roman(n):
    # 用小写罗马数字，避免大写的 I 在无衬线字体里被误看成数字 1
    vals = [(1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
            (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
            (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    out = ""
    for value, symbol in vals:
        while n >= value:
            out += symbol
            n -= value
    return out


def find_body_page(pdf_path, needle):
    """在正文 PDF 中查找第一处包含指定文字的身体页码（1 起）。"""
    doc = pymupdf.open(pdf_path)
    page_no = 1
    for i, page in enumerate(doc):
        if needle in page.get_text():
            page_no = i + 1
            break
    doc.close()
    return page_no


def stamp_headers(doc, start, end):
    """用随书黑体绘制页眉，避免 Chromium 页眉模板回退到系统字体。"""
    fontfile = str(FONT_DIR / "NotoSansSC-Regular.ttf")
    font = pymupdf.Font(fontfile=fontfile)
    left = 17 * PT_PER_MM
    for i in range(start, end):
        page = doc[i]
        if page.rect.width > page.rect.height:
            continue
        page.insert_text((left, HEADER_BASELINE), HEADER_LEFT,
                         fontname="BookHdr", fontfile=fontfile,
                         fontsize=HEADER_SIZE, color=HEADER_COLOR)
        tw = font.text_length(HEADER_RIGHT, fontsize=HEADER_SIZE)
        page.insert_text((page.rect.width - left - tw, HEADER_BASELINE),
                         HEADER_RIGHT, fontname="BookHdr", fontfile=fontfile,
                         fontsize=HEADER_SIZE, color=HEADER_COLOR)


def stamp_page_numbers(doc, body_start, roman_start):
    for i in range(1, doc.page_count - 1):
        page = doc[i]
        w, h = page.rect.width, page.rect.height
        if w > h:
            # 横向的毕业证书页不盖页码
            continue
        if i < roman_start:
            # 封面、扉页、编著信息页不标页码
            continue
        if i < body_start:
            txt = to_roman(i - roman_start + 1)   # 序与目录：i、ii、iii……
        else:
            txt = str(i - body_start + 1)  # 正文：从 1 开始
        cx, cy, r = w - 48 - 9.5, h - 32, 9.5
        page.draw_circle((cx, cy), r, color=None, fill=(0.898, 0.42, 0.29), width=0)
        tw = pymupdf.get_text_length(txt, fontname="hebo", fontsize=8.2)
        page.insert_text((cx - tw / 2, cy + 2.9), txt, fontname="hebo",
                         fontsize=8.2, color=(1, 1, 1))


PT_PER_MM = 72 / 25.4


def _page_content_bottom(page):
    """页面正文内容的最低点（排除页眉/页脚），用于估算页底留白。"""
    bottom = 0.0
    for b in page.get_text("blocks"):
        if b[6] != 0:  # 仅文本块
            continue
        y0, y1, txt = b[1], b[3], b[4]
        if y1 < 30 or y0 > 635 or not txt.strip():
            continue
        bottom = max(bottom, y1)
    for im in page.get_images(full=True):
        for r in page.get_image_rects(im[0]):
            if r.y0 < 635:
                bottom = max(bottom, r.y1)
    return bottom


def fit_figures(pdf_path, chapter_starts, fig_caps,
                usable_bottom, gap_min=110, floor_mm=32, overhead_pt=45):
    """扫描页底大留白：若是下一张图放不下导致的，就把该图按可用高度记入 fig_caps。

    返回 True 表示 fig_caps 有更新（需要重渲染）。
    """
    doc = pymupdf.open(pdf_path)
    n = doc.page_count
    img_prefix = [0] * (n + 1)
    for i in range(n):
        img_prefix[i + 1] = img_prefix[i] + len(doc[i].get_images(full=True))
    changed = False
    for i in range(n):
        pno = i + 1
        if pno <= 2 or pno >= n:
            continue
        if (pno + 1) in chapter_starts:  # 下一章起点，页尾留白属正常
            continue
        gap = usable_bottom - _page_content_bottom(doc[i])
        if gap < gap_min:
            continue
        nxt = doc[i + 1]
        top_imgs = [r for im in nxt.get_images(full=True)
                    for r in nxt.get_image_rects(im[0]) if r.y0 < 150]
        if not top_imgs:  # 不是图片被推走导致的留白
            continue
        idx = img_prefix[pno]  # 下页首图的全局序号（与 HTML 中 figure 顺序一致）
        target_mm = (gap - overhead_pt) / PT_PER_MM  # 预留图注 + 上下边距 + 前一块的段后距
        cur = fig_caps.get(idx)
        if cur is not None and target_mm >= cur - 1:
            target_mm = cur * 0.92  # 已缩过仍被推走，继续按 8% 递减收敛
        target_mm = round(target_mm, 1)
        if target_mm < floor_mm:
            continue
        if cur is None or target_mm < cur - 1:
            fig_caps[idx] = target_mm
            changed = True
    doc.close()
    return changed


def main():
    compress_images()
    print("compressed images:", len(IMAGE_MAP), "->", RELEASE_IMG)
    sections = build_sections()
    # 编著信息页没有大标题、不参与章节起始页映射
    page_sections = [s for s in sections if s["kind"] != "credits"]
    print("sections:", len(sections), "| page sections:", len(page_sections))
    usable_bottom = 630.0
    fig_caps = {}
    final_body = None
    page_map = None
    chapter_starts = set()
    for outer in range(5):
        page_map = None
        body_pdf = None
        for attempt in range(4):
            html_text = build_html(sections, page_map)
            pdf_path = TMP / ("body_%d_%d.pdf" % (outer + 1, attempt + 1))
            print("render", outer + 1, "-", attempt + 1)
            render_pdf(html_text, pdf_path, fig_caps)
            pages = section_pages(pdf_path, len(page_sections))
            chapter_starts = set(pages.values())
            new_map = {s["key"]: pages[i] for i, s in enumerate(page_sections)}
            if page_map == new_map:
                body_pdf = pdf_path
                break
            page_map = new_map
            body_pdf = pdf_path
        if body_pdf is None:
            raise RuntimeError("渲染失败")
        final_body = body_pdf
        changed = fit_figures(body_pdf, chapter_starts, fig_caps, usable_bottom)
        print("figure caps:", dict(fig_caps), "| changed:", changed)
        if not changed:
            break
    if final_body is None:
        raise RuntimeError("渲染失败")

    body = pymupdf.open(final_body)
    print("body pages:", body.page_count)

    cover = pymupdf.open()
    pw, ph = PAGE_W_MM / 25.4 * 72, PAGE_H_MM / 25.4 * 72
    cp = cover.new_page(width=pw, height=ph)
    cp.insert_image(pymupdf.Rect(0, 0, pw, ph), stream=_pymupdf_image_bytes(COVER))

    out = pymupdf.open()
    out.insert_pdf(cover)
    out.insert_pdf(body)

    # 最后一页：横向毕业证书，可沿虚线裁剪
    CERT = _compressed_or_src(ROOT / "配图" / "毕业证书.png")
    cert_w, cert_h = 240 / 25.4 * 72, 180 / 25.4 * 72
    cert_page = out.new_page(width=cert_w, height=cert_h)
    img_w = 220 / 25.4 * 72
    img_h = img_w * 1080 / 1920
    x0 = (cert_w - img_w) / 2
    y0 = (cert_h - img_h) / 2
    cert_page.insert_image(pymupdf.Rect(x0, y0, x0 + img_w, y0 + img_h),
                           stream=_pymupdf_image_bytes(CERT))
    pad = 4 / 25.4 * 72
    cert_page.draw_rect(
        pymupdf.Rect(x0 - pad, y0 - pad, x0 + img_w + pad, y0 + img_h + pad),
        color=(0.78, 0.62, 0.15), width=0.8, dashes="[3 3] 0")
    cert_page_no = out.page_count

    # 封底
    BACK = _compressed_or_src(ROOT / "配图" / "代码岛封底.png")
    back_page = out.new_page(width=pw, height=ph)
    back_page.insert_image(pymupdf.Rect(0, 0, pw, ph), stream=_pymupdf_image_bytes(BACK))

    stamp_headers(out, 1, 1 + body.page_count)
    stamp_page_numbers(out, page_map["preface"], page_map["front-xu"])
    out.set_metadata({
        "title": "代码岛：小学生零基础Python编程",
        "author": "凤城老人",
        "subject": "写给 8—12 岁的 Python 零基础教程",
        "keywords": "Python, 少儿编程, 代码岛, 零基础",
        "creator": "代码岛排版",
    })

    book = [[1, "封面", 1]]
    credits_page = find_body_page(final_body, "编著信息")
    toc_page = find_body_page(final_body, "目录")
    book.append([1, "编著信息", credits_page + 1])
    book.append([1, "序", page_map["front-xu"] + 1])
    book.append([1, "目录", toc_page + 1])
    book.append([1, "前言", page_map["preface"] + 1])
    lessons = [s for s in sections if s["kind"] == "lesson"]
    apps = [s for s in sections if s["kind"] == "appendix"]
    for label, rng in PARTS:
        items = [s for s in lessons if s["num"] in rng]
        if items:
            book.append([1, label, page_map[items[0]["key"]] + 1])
            for s in items:
                book.append([2, s["toc_title"], page_map[s["key"]] + 1])
    if apps:
        book.append([1, "附录", page_map[apps[0]["key"]] + 1])
        for s in apps:
            book.append([2, s["toc_title"], page_map[s["key"]] + 1])
    answers = [s for s in sections if s["kind"] == "answers"]
    if answers:
        book.append([1, "参考答案", page_map[answers[0]["key"]] + 1])
    book.append([1, "毕业证书", cert_page_no])
    book.append([1, "封底", out.page_count])
    out.set_toc(book)

    out.save(str(FINAL), garbage=4, deflate=True)
    print("saved", FINAL, "pages", out.page_count)
    print("page_map", page_map)


if __name__ == "__main__":
    main()
