"""生成《代码岛：小学生零基础Python编程》EPUB 电子书。

复用 tools/build_pdf.py 里的章节收集与 Markdown→HTML 逻辑，把每一章打包成
EPUB 的一个 XHTML 文档，并把正文中引用到的配图一并嵌入（相对路径引用）。

用法：
    .venv/bin/python tools/build_epub.py

依赖：
    .venv/bin/pip install ebooklib -i https://mirrors.aliyun.com/pypi/simple/

输出：
    release/代码岛小学生零基础Python编程.epub
"""

import html as htmlmod
import re
import sys
from pathlib import Path
from urllib.parse import unquote

# 让脚本在任何工作目录下都能 import 到同级的 build_pdf
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_pdf as bb  # noqa: E402  (build_sections / IMAGE_MAP / PARTS / PYG_CSS / COVER)

from ebooklib import epub  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

FINAL = bb.ROOT / "release" / "代码岛小学生零基础Python编程.epub"
FINAL.parent.mkdir(parents=True, exist_ok=True)

# 正文配图在 HTML 里是压缩后的 file:// 绝对路径（JPEG/PNG），EPUB 里改成相对路径 images/<文件名>
# 不使用 WebP：EPUB 3.3 才正式支持 WebP，旧版阅读器（如老 Kindle）会显示白图。
IMG_SRC_RE = re.compile(r'src="file://[^"]*/([^"/]+\.(?:png|jpe?g))"')

# 随仓库分发的字体子集（与 PDF 共用）：标题思源黑体、正文思源宋体、代码 Ubuntu Mono。
FONT_FILES = [
    "NotoSerifSC-Regular.ttf", "NotoSerifSC-Bold.ttf",
    "NotoSansSC-Regular.ttf", "NotoSansSC-Bold.ttf",
    "UbuntuMono-Regular.ttf", "UbuntuMono-Bold.ttf",
]
FONT_LICENSES = [
    "LICENSE-NotoSansSC.txt", "LICENSE-NotoSerifSC.txt", "LICENSE-UbuntuMono.txt",
]

EPUB_FONT_CSS = "\n".join(
    '@font-face{font-family:"%s";src:url("fonts/%s") format("truetype");'
    "font-weight:%d;font-style:normal;}"
    % (family, filename, weight)
    for family, weight, filename in [
        ("Book Serif", 400, "NotoSerifSC-Regular.ttf"),
        ("Book Serif", 700, "NotoSerifSC-Bold.ttf"),
        ("Book Sans", 400, "NotoSansSC-Regular.ttf"),
        ("Book Sans", 700, "NotoSansSC-Bold.ttf"),
        ("Book Mono", 400, "UbuntuMono-Regular.ttf"),
        ("Book Mono", 700, "UbuntuMono-Bold.ttf"),
    ]
)

# ---- 电子书样式：复用 PDF 的 pygments 配色，再叠加适合阅读器的排版 ----
# @namespace 必须排在其他样式规则之前
EPUB_CSS = ('@namespace epub "http://www.idpf.org/2007/ops";\n'
            + bb.PYG_CSS + "\n" + EPUB_FONT_CSS + r"""
body {
  font-family: "Book Serif", "Noto Serif SC", "Source Han Serif SC",
               "Songti SC", serif;
  font-size: 1em;
  line-height: 1.85;
  color: #2A3B42;
  -webkit-hyphens: none;
  adobe-hyphenate: none;
}
h1.ch-title, h2, h3, .ch-badge, .answer-label {
  font-family: "Book Sans", "Noto Sans SC", "Source Han Sans SC", sans-serif;
}
h1.ch-title {
  font-size: 1.6em;
  color: #1B4A55;
  line-height: 1.4;
  margin: 0.4em 0 0.8em;
  page-break-after: avoid;
}
.ch-badge {
  display: inline-block;
  background: #E56B4A;
  color: #FFFFFF;
  font-size: 0.9em;
  font-weight: 700;
  padding: 0.15em 0.9em;
  border-radius: 999px;
  margin-bottom: 0.5em;
}
.ch-badge.mint { background: #2E8B74; }
h2 { font-size: 1.25em; color: #D9633F; border-left: 4px solid #FFD84D;
     padding-left: 0.5em; page-break-after: avoid; }
h3 { font-size: 1.1em; color: #237A67; page-break-after: avoid; }
p { margin: 0 0 0.6em; text-align: justify; }
.xu-body p { text-indent: 2em; }
.xu-body p:last-child { text-align: right; text-indent: 0; }
blockquote {
  margin: 0.6em 0; padding: 0.5em 0.8em;
  background: #EFF8FC; border-left: 4px solid #6EC1E4;
  border-radius: 0 6px 6px 0; color: #31525E;
}
code {
  font-family: "Book Mono", "Ubuntu Mono", "Book Sans", "Noto Sans SC", monospace;
  font-size: 0.85em; background: #FFF1C9; color: #B34A2C;
  padding: 0 0.2em; border-radius: 3px;
}
pre {
  font-family: "Book Mono", "Ubuntu Mono", "Book Sans", "Noto Sans SC", monospace;
  font-size: 0.82em; line-height: 1.55; color: #33505A;
  background: #F2F8FA; border-left: 4px solid #8FC7DB;
  border-radius: 6px; padding: 0.6em 0.8em;
  white-space: pre-wrap; word-break: break-word;
}
.codehilite { background: #FFF8E6; border-left: 4px solid #F4B942;
              border-radius: 6px; padding: 0.6em 0.8em; }
.codehilite pre { background: transparent; border: 0; padding: 0; margin: 0; }
table { width: 100%; border-collapse: collapse; font-size: 0.85em;
        page-break-inside: auto; }
th { background: #FFE6A0; color: #253A42; font-weight: 700;
     padding: 4px 6px; border: 0.5px solid #E6D6B8; text-align: left; }
td { padding: 4px 6px; border: 0.5px solid #E6D6B8; vertical-align: top; }
tbody tr:nth-child(even) { background: #FDF9EE; }
figure.book-fig { margin: 0.8em 0; text-align: center; page-break-inside: avoid; }
figure.book-fig img { max-width: 100%; max-height: 90vh;
                      border: 1px solid #E6DCC6; border-radius: 6px; }
figure.book-fig figcaption { font-size: 0.78em; color: #7C8A8E;
                             line-height: 1.5; margin-top: 0.3em; }
.answer { background: #F1FAF6; border: 1px dashed #6FC3A8; border-radius: 8px;
          padding: 0.6em 0.8em; margin: 0.5em 0; }
.answer-label { display: inline-block; background: #2E8B74; color: #FFF;
                font-size: 0.75em; font-weight: 700; padding: 0.1em 0.8em;
                border-radius: 999px; margin-bottom: 0.4em; }
.cover-page { text-align: center; }
.cover-page img { max-width: 100%; }
""")


def rewrite_images(html_text):
    """把 file:// 图片绝对路径改成 EPUB 内相对路径，返回 (新html, 引用到的图片名集合)。

    注意：Path.as_uri() 会把中文/空格百分号编码（如 老和尚.png → %E8%80%81…），
    必须 unquote 还原成原始文件名，才能匹配 IMAGE_MAP 的键，也才能在 EPUB 里
    用人类可读的文件名引用。
    """
    used = set()

    def repl(m):
        name = unquote(m.group(1))
        used.add(name)
        return 'src="images/%s"' % name

    return IMG_SRC_RE.sub(repl, html_text), used


def chapter_heading(sec):
    badge_cls = "ch-badge mint" if sec["kind"] in ("preface", "appendix", "answers") else "ch-badge"
    return ('<div class="%s">%s</div>\n<h1 class="ch-title">%s</h1>'
            % (badge_cls, htmlmod.escape(sec["badge"]), htmlmod.escape(sec["title"])))


def main():
    bb.compress_images()
    print("compressed images:", len(bb.IMAGE_MAP), "->", bb.RELEASE_IMG)
    sections = bb.build_sections()
    print("sections:", len(sections))

    book = epub.EpubBook()
    book.set_identifier("coding-island-children-book")
    book.set_title("代码岛：小学生零基础Python编程")
    book.set_language("zh-CN")
    book.add_author("凤城老人")
    book.add_metadata("DC", "description", "写给 8—12 岁的 Python 零基础教程")
    book.add_metadata("DC", "publisher", "代码岛")

    # 封面：注册封面图（带元数据），并生成封面页放在书脊最前
    cover_bytes = bb.COVER.read_bytes()
    book.set_cover("cover" + bb.COVER.suffix.lower(), cover_bytes, create_page=True)

    # 样式
    css = epub.EpubItem(uid="book-css", file_name="style.css",
                        media_type="text/css", content=EPUB_CSS.encode("utf-8"))
    book.add_item(css)

    # 字体与许可证一并打包，阅读器可按 CSS 使用内嵌字体
    for idx, name in enumerate(FONT_FILES):
        book.add_item(epub.EpubItem(
            uid="font-%02d" % idx, file_name="fonts/%s" % name,
            media_type="font/ttf",
            content=(bb.FONT_DIR / name).read_bytes(),
        ))
    for idx, name in enumerate(FONT_LICENSES):
        book.add_item(epub.EpubItem(
            uid="font-license-%02d" % idx, file_name="fonts/%s" % name,
            media_type="text/plain",
            content=(bb.FONT_DIR / name).read_bytes(),
        ))

    # 先扫描所有章节引用到的配图，统一加入 EPUB
    used_images = set()
    bodies = {}
    for sec in sections:
        body, imgs = rewrite_images(sec["html"])
        bodies[sec["key"]] = body
        used_images |= imgs

    missing = []
    embedded = 0
    for idx, name in enumerate(sorted(used_images)):
        # name 已被 rewrite_images 还原成 xxx.jpg/png，直接从 release/images 读取
        path = bb.RELEASE_IMG / name
        if not path.exists():
            missing.append(name)
            continue
        # uid 用序号，避免文件名里的空格/中文造成非法 XML ID；file_name 保留原名
        media_type = "image/png" if name.lower().endswith(".png") else "image/jpeg"
        item = epub.EpubItem(uid="img-%03d" % idx, file_name="images/%s" % name,
                             media_type=media_type, content=path.read_bytes())
        book.add_item(item)
        embedded += 1
    if missing:
        print("MISSING IMAGES (skipped in epub):", sorted(set(missing)))
    print("images referenced:", len(used_images), "| embedded:", embedded)

    # 章节文档
    chapters = []  # list of (sec, EpubHtml)
    for sec in sections:
        body = bodies[sec["key"]]
        if sec["kind"] == "xu":
            body = '<div class="xu-body">%s</div>' % body
        if not body.strip():
            body = "<p>（本章节暂无内容）</p>"
        ch = epub.EpubHtml(title=sec["toc_title"],
                           file_name="%s.xhtml" % sec["key"], lang="zh-CN")
        ch.content = chapter_heading(sec) + "\n" + body
        ch.add_item(css)
        book.add_item(ch)
        chapters.append((sec, ch))

    # 书脊：封面页 ebooklib 已自动放在最前，其后是 nav + 各章
    book.spine = ["nav"] + [ch for _, ch in chapters]

    # 目录：按篇章分组嵌套
    lessons = [(s, c) for s, c in chapters if s["kind"] == "lesson"]
    apps = [(s, c) for s, c in chapters if s["kind"] == "appendix"]
    preface = [(s, c) for s, c in chapters if s["kind"] == "preface"]
    answers = [(s, c) for s, c in chapters if s["kind"] == "answers"]

    toc = []
    if preface:
        toc.append(preface[0][1])
    for label, rng in bb.PARTS:
        items = [c for s, c in lessons if s["num"] in rng]
        if items:
            toc.append((epub.Section(label), items))
    if apps:
        toc.append((epub.Section("附录"), [c for _, c in apps]))
    if answers:
        toc.append((epub.Section("参考答案"), [c for _, c in answers]))
    book.toc = toc

    # nav / ncx
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    epub.write_epub(str(FINAL), book, {})
    print("saved:", FINAL)


if __name__ == "__main__":
    main()
