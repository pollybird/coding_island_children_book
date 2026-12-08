# 第三方组件声明

本仓库的构建产物（PDF、EPUB）内嵌了以下字体。字体文件位于 `fonts/`，随仓库分发，构建时无需联网下载。

## 思源黑体 / 思源宋体（Noto Sans SC / Noto Serif SC）

- 用途：PDF 与 EPUB 的标题（Noto Sans SC）、正文（Noto Serif SC）。
- 版权：Copyright 2014—2021 Adobe (http://www.adobe.com/)，保留字体名称 “Source”；Noto Serif SC 部分版权归 Google Inc. 所有。
- 许可证：SIL Open Font License, Version 1.1。
- 来源：
  - https://github.com/google/fonts/tree/main/ofl/notosanssc
  - https://github.com/google/fonts/tree/main/ofl/notoserifsc
- 修改说明：为控制仓库与电子书体积，已从官方可变字体中实例化 Regular / Bold 两个字重，并子集化为本书实际使用的字符集；未更改字形设计。
- 许可证全文：`fonts/LICENSE-NotoSansSC.txt`、`fonts/LICENSE-NotoSerifSC.txt`。

## Ubuntu Mono

- 用途：PDF 与 EPUB 的代码块与行内代码。
- 版权：Copyright 2011 Canonical Ltd.
- 许可证：Ubuntu Font Licence 1.0。
- 来源：https://github.com/google/fonts/tree/main/ufl/ubuntumono
- 修改说明：未修改，原样随仓库分发。
- 许可证全文：`fonts/LICENSE-UbuntuMono.txt`。

## 说明

字体子集由 `tools/build_fonts.py` 生成；脚本内固定了源字体的下载地址与 SHA-256 校验值，避免版本漂移。正文中少量 emoji 与特殊符号由系统 emoji 字体回退显示，不属于上述字体文件。
