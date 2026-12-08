"""生成随书字体的子集文件（放入 fonts/，构建时直接使用，无需联网）。

字体方案：
- 标题：思源黑体（Google Fonts 版 Noto Sans SC，TrueType 轮廓）
- 正文：思源宋体（Google Fonts 版 Noto Serif SC，TrueType 轮廓）
- 代码：Ubuntu Mono

为什么用 TTF 而不是 OTF：Chromium 打印 PDF 时，CFF 轮廓的 OTF 会被转成
Type3 字形，文字不可搜索；TrueType 轮廓会以 Type0 内嵌，可正常检索。

为什么提交子集而不是完整字体：完整思源黑体/宋体约 41 MB，子集只保留本书
用到的 1600 多个字符，六个文件合计约 3 MB。构建时不再下载、不依赖系统字体。

需要重新生成时（书稿新增了生僻字等情况）：
    python -m pip install fonttools
    python tools/build_fonts.py
脚本会把官方源字体下载到 fonts/.sources/（已 gitignore），再生成 fonts/ 下的
六个 TTF。源字体固定 URL 与 SHA-256，避免版本漂移。
"""

import hashlib
import sys
import urllib.request
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = ROOT / "fonts"
SRC_DIR = FONT_DIR / ".sources"
FONT_DIR.mkdir(exist_ok=True)
SRC_DIR.mkdir(exist_ok=True)

SOURCES = {
    "NotoSansSC-VF.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf",
        "a3041811a78c361b1de50f953c805e0244951c21c5bd412f7232ef0d899af0da",
    ),
    "NotoSerifSC-VF.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/notoserifsc/NotoSerifSC%5Bwght%5D.ttf",
        "050080d9255a86808f2945bffac582b31ef32bc36411ce29563b4961670c66f9",
    ),
    "UbuntuMono-Regular.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ufl/ubuntumono/UbuntuMono-Regular.ttf",
        "b35dd9d2131d5d83a9b87fe9ad22c6288fa3d17688d43302c14da29812417d63",
    ),
    "UbuntuMono-Bold.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ufl/ubuntumono/UbuntuMono-Bold.ttf",
        "11f15c3a6bbd998a8695fdefb3475931c3789aa035d7546f2efe78e83b352f6b",
    ),
}

# 可变字体 -> 静态字重
VARIABLE_JOBS = [
    ("NotoSerifSC-VF.ttf", 400, "NotoSerifSC-Regular.ttf"),
    ("NotoSerifSC-VF.ttf", 700, "NotoSerifSC-Bold.ttf"),
    ("NotoSansSC-VF.ttf", 400, "NotoSansSC-Regular.ttf"),
    ("NotoSansSC-VF.ttf", 700, "NotoSansSC-Bold.ttf"),
]

# 不需要保留的符号/emoji 区段（这些由系统 emoji 字体回退）
SKIP_RANGES = [
    (0x1F000, 0x1FAFF),
    (0x2600, 0x27BF),
    (0xFE00, 0xFE0F),
]


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_sources() -> None:
    for name, (url, digest) in SOURCES.items():
        path = SRC_DIR / name
        if path.exists() and _sha256(path) == digest:
            continue
        print("download:", name)
        urllib.request.urlretrieve(url, path)
        if _sha256(path) != digest:
            raise RuntimeError("校验失败：" + name)


def collect_chars() -> str:
    """收集书稿与构建脚本里的全部字符，供字体子集使用。"""
    chars = {" ", "\u00a0"}
    texts = list((ROOT / "docs").glob("*.md"))
    texts += [ROOT / "README.md", ROOT / "CHANGELOG.md"]
    texts += list((ROOT / "tools").glob("*.py"))
    for p in texts:
        if p.exists():
            chars.update(p.read_text(encoding="utf-8"))
    # 去掉 emoji / 纯控制字符
    out = []
    for c in sorted(chars):
        cp = ord(c)
        if any(a <= cp <= b for a, b in SKIP_RANGES):
            continue
        if cp < 32:
            continue
        out.append(c)
    return "".join(out)


def _subset(src: Path, dst: Path, text: str) -> None:
    font = TTFont(src)
    options = subset.Options()
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    options.name_legacy = True
    options.notdef_outline = True
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(text=text)
    subsetter.subset(font)
    font.save(dst)
    font.close()


def _must_cover(c: str) -> bool:
    """只把 CJK、CJK 标点与 ASCII 视为必须覆盖；其余符号交给系统字体回退。"""
    cp = ord(c)
    if cp < 128:
        return True
    if 0x3000 <= cp <= 0x303F:      # CJK 标点
        return True
    if 0x4E00 <= cp <= 0x9FFF:      # CJK 统一汉字
        return True
    if 0xFF00 <= cp <= 0xFFEF:      # 全角符号
        return True
    if 0x3400 <= cp <= 0x4DBF:      # 扩展 A
        return True
    return False


def check_coverage(char_text: str) -> None:
    cjk_required = [c for c in char_text if _must_cover(c)]
    ascii_required = [c for c in char_text if ord(c) < 128]
    jobs = {
        "NotoSerifSC-Regular.ttf": cjk_required,
        "NotoSansSC-Regular.ttf": cjk_required,
        "UbuntuMono-Regular.ttf": ascii_required,
    }
    for name, required in jobs.items():
        font = TTFont(FONT_DIR / name)
        cmap = set()
        for table in font["cmap"].tables:
            cmap.update(table.cmap.keys())
        font.close()
        missing = sorted({c for c in required if ord(c) not in cmap})
        if missing:
            raise RuntimeError("%s 缺少字符：%r" % (name, missing[:30]))


def main() -> None:
    ensure_sources()
    text = collect_chars()
    print("unique chars:", len(text))
    for src_name, weight, out_name in VARIABLE_JOBS:
        src = TTFont(SRC_DIR / src_name)
        static = instantiateVariableFont(src, {"wght": weight}, inplace=False,
                                         updateFontNames=True)
        tmp = FONT_DIR / ("_tmp_" + out_name)
        static.save(tmp)
        static.close()
        src.close()
        print("subset:", out_name)
        _subset(tmp, FONT_DIR / out_name, text)
        tmp.unlink()
    # Ubuntu Mono 是静态字体，按许可要求不做修改，原样随仓库分发
    for name in ("UbuntuMono-Regular.ttf", "UbuntuMono-Bold.ttf"):
        (FONT_DIR / name).write_bytes((SRC_DIR / name).read_bytes())
    check_coverage(text)
    print("done ->", FONT_DIR)


if __name__ == "__main__":
    sys.exit(main())
