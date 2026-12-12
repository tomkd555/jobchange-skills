"""job-change-support: Word（.docx）ファイルの本文をテキストに出力するツール。

標準ライブラリのみで、word/document.xml の本文を先頭から順に読む。
履歴書と職務経歴書を career/sources/ に保存するときに、利用者の .docx を読むために使う。

- 段落は 1 行にする。
- 表は 1 行を表の 1 行にし、セルをタブでつなぐ。セルの中の段落は半角スペースでつなぐ。
  履歴書の表の行で、年、月、内容が 1 行にまとまる。
- タブは w:tab をタブに、w:br と w:cr は改行にする（表のセルの中では半角スペースにする）。
- 入れ子の表は、外の表の行のセルに畳んで 1 回だけ出力する。
- コンテンツコントロールとカスタム XML の中も読む。mc:AlternateContent は mc:Choice を読み、mc:Fallback は読まない。
  テキストボックスの段落は、そのボックスを置いた段落の行の後に、段落ごとの行にする。
- 出力先のフォルダーがなければ作る。

CLI:
    python docx_text.py <file.docx> --out <テキストファイル>

終了コード: 0 = 出力した、1 = Word のファイルとして読めない
"""
from __future__ import annotations

import argparse
import os
import sys
import xml.etree.ElementTree as ET
import zipfile

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
_BODY_PART = "word/document.xml"
# 書式の設定。w:pPr の中の w:tab はタブ位置の定義なので、本文のタブとして読まない。
_SKIP = {_W + "pPr", _W + "rPr", _W + "tblPr", _W + "trPr", _W + "tcPr", _W + "tblGrid", _W + "sdtPr",
         _W + "customXmlPr"}
# 中身の段落、行、セルを、そのまま包んでいる入れ物。
_WRAPPERS = {_W + "sdt", _W + "sdtContent", _W + "customXml"}


class DocxError(Exception):
    """Word のファイルとして読めないことを表す。"""


def _unwrapped(container: ET.Element):
    """入れ物（コンテンツコントロールとカスタム XML）を開いて、中の要素を順に返す。"""
    for child in container:
        if child.tag in _WRAPPERS:
            yield from _unwrapped(child)
        else:
            yield child


def _paragraph_lines(paragraph: ET.Element) -> list[str]:
    """段落の行を返す。先頭が段落の本文で、テキストボックスの段落が続く。"""
    parts: list[str] = []
    boxes: list[str] = []

    def walk(element: ET.Element) -> None:
        for child in element:
            if child.tag in _SKIP:
                continue
            if child.tag == _W + "t":
                parts.append(child.text or "")
            elif child.tag == _W + "tab":
                parts.append("\t")
            elif child.tag in (_W + "br", _W + "cr"):
                parts.append("\n")
            elif child.tag == _W + "txbxContent":
                boxes.extend(_block_lines(child))
            elif child.tag == _MC + "AlternateContent":
                for choice in child.findall(_MC + "Choice"):
                    walk(choice)
            else:
                walk(child)

    walk(paragraph)
    return ["".join(parts)] + boxes


def _block_lines(container: ET.Element) -> list[str]:
    """段落と表を順に読み、行のリストを返す。

    表の行は、セルをタブでつなぐ。セルの中の行は半角スペースでつなぎ、入れ子の表の本文もセルに畳む。
    """
    lines: list[str] = []
    for child in _unwrapped(container):
        if child.tag == _W + "p":
            lines += _paragraph_lines(child)
        elif child.tag == _W + "tbl":
            for row in _unwrapped(child):
                if row.tag != _W + "tr":
                    continue
                cells = [
                    " ".join(line.replace("\n", " ").replace("\t", " ") for line in _block_lines(cell))
                    for cell in _unwrapped(row) if cell.tag == _W + "tc"
                ]
                lines.append("\t".join(cells))
        elif child.tag not in _SKIP:
            lines += _block_lines(child)
    return lines


def docx_to_text(path: str) -> str:
    """.docx の本文を、1 行ごとに改行で終わるテキストにして返す。Word のファイルでなければ DocxError を送出する。"""
    try:
        with zipfile.ZipFile(path) as z:
            data = z.read(_BODY_PART)
    except (OSError, zipfile.BadZipFile, KeyError) as e:
        raise DocxError(f"Word のファイルとして読めない: {path}（{type(e).__name__}）") from e
    try:
        root = ET.fromstring(data)
    except ET.ParseError as e:
        raise DocxError(f"本文の XML を読めない: {path}（{e}）") from e
    body = root.find(_W + "body")
    if body is None:
        raise DocxError(f"本文がない: {path}")
    return "".join(line + "\n" for line in _block_lines(body))


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    parser = argparse.ArgumentParser(description="Word（.docx）ファイルの本文を、テキストファイルに出力する")
    parser.add_argument("path", help="読む Word ファイル（.docx）")
    parser.add_argument("--out", required=True, help="出力するテキストファイル")
    args = parser.parse_args(argv)
    try:
        text = docx_to_text(args.path)
        parent = os.path.dirname(args.out)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except (DocxError, OSError) as e:
        print(f"エラー: {e}", file=sys.stderr)
        return 1
    print(f"出力した: {args.out}（{text.count(chr(10))} 行）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
