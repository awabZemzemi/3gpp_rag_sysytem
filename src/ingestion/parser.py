import re
from collections import Counter
from collections.abc import Iterator
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

from .schemas import Paragraph, Section, Specification, Table, TableCell, TableRow

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
SPEC_VERSION = re.compile(r"\b3GPP\s+TS\s+(\d{2}\.\d{3})\s+V(\d+\.\d+\.\d+)\b", re.I)
RELEASE = re.compile(r"\bRelease\s+(\d+)\b", re.I)
HEADING_STYLE = re.compile(r"(?:Heading|H)\d+", re.I)
CLAUSE = re.compile(r"((?:[A-Z]+\.)?\d+[A-Z]*(?:\.\d+[A-Z]*)*)\s+(.+)", re.I)
ANNEX = re.compile(r"Annex\s+([A-Z]+)\s*(?:\((informative|normative)\))?\s*:\s*(.+)", re.I)
TABLE_CAPTION = re.compile(r"Table\s+(?:[A-Z]+\.)?\d[\w.]*(?:\s*[-–]\s*\d+)?\s*:", re.I)


def _value(element: ET.Element, *path: str) -> str | None:
    item = element.find("/".join(W + name for name in path))
    return item.get(W + "val") if item is not None else None


def _style(paragraph: ET.Element) -> str:
    return _value(paragraph, "pPr", "pStyle") or ""


def _paragraph_text(paragraph: ET.Element) -> str:
    # Field instructions, proofing marks, and rendered page breaks have no visible text.
    pieces = []
    for run in paragraph.iter(W + "r"):
        for item in run:
            if item.tag == W + "t":
                pieces.append(item.text or "")
            elif item.tag == W + "tab":
                pieces.append("\t")
            elif item.tag == W + "cr" or (
                item.tag == W + "br" and item.get(W + "type", "textWrapping") == "textWrapping"
            ):
                pieces.append("\n")
            elif item.tag == W + "noBreakHyphen":
                pieces.append("\u2011")
    return "".join(pieces).strip()


def _word_blocks(container: ET.Element) -> Iterator[ET.Element]:
    for child in container:
        if child.tag in {W + "p", W + "tbl"}:
            yield child
        elif child.tag == W + "sdt":
            content = child.find(W + "sdtContent")
            if content is not None:
                yield from _word_blocks(content)


def _is_contents(style: str, text: str) -> bool:
    return bool(re.fullmatch(r"TOC(?:\d+|Heading)", style, re.I)) or (
        style == "TT" and text.casefold() in {"contents", "table of contents"}
    )


def _read_metadata(cover_text: list[str]) -> Specification:
    cover = "\n".join(cover_text)
    versions = set(SPEC_VERSION.findall(cover))
    releases = set(RELEASE.findall(cover))
    if len(versions) != 1 or len(releases) != 1:
        raise ValueError("The cover must identify one 3GPP TS number, version, and release.")
    ((spec_number, version),) = versions
    (release,) = releases
    return Specification(
        specification_id=f"TS {spec_number}", version=version, release=int(release)
    )


def _read_table(element: ET.Element, caption: str | None = None) -> Table:
    column_count = len(element.findall(f"{W}tblGrid/{W}gridCol"))
    rows = []
    for row_element in element.findall(W + "tr"):
        column = int(_value(row_element, "trPr", "gridBefore") or "0")
        header = row_element.find(f"{W}trPr/{W}tblHeader")
        is_header = header is not None and header.get(W + "val") not in {"0", "false", "off"}
        cell_styles = set()
        cells = []
        for cell_element in row_element.findall(W + "tc"):
            span = int(_value(cell_element, "tcPr", "gridSpan") or "1")
            merge = cell_element.find(f"{W}tcPr/{W}vMerge")
            vertical_merge = None if merge is None else merge.get(W + "val", "continue")
            blocks = []
            for child in _word_blocks(cell_element):
                if child.tag == W + "tbl":
                    blocks.append(_read_table(child))
                elif text := _paragraph_text(child):
                    blocks.append(Paragraph(text=text))
                    cell_styles.add(_style(child))
            cells.append(
                TableCell(column=column, span=span, vertical_merge=vertical_merge, blocks=blocks)
            )
            column += span
        column += int(_value(row_element, "trPr", "gridAfter") or "0")
        column_count = max(column_count, column)
        rows.append(TableRow(is_header=is_header or cell_styles == {"TAH"}, cells=cells))
    return Table(caption=caption, column_count=column_count, rows=rows)


def parse_document(path: Path) -> list[Section]:
    """Parse the main story of a 3GPP DOCX in its original block order."""
    if path.suffix.lower() != ".docx":
        raise ValueError(f"Expected a 3GPP .docx file, got {path.name!r}.")
    try:
        with ZipFile(path) as archive:
            root = ET.fromstring(archive.read("word/document.xml"))
    except (BadZipFile, KeyError, ET.ParseError) as exc:
        raise ValueError(f"Cannot read the Word document in {path.name!r}.") from exc
    body = root.find(W + "body")
    if body is None:
        raise ValueError(f"The Word document {path.name!r} has no main body.")

    cover_text = []
    reading_cover = True
    specification = None
    sections = []
    occurrences: Counter[str | None] = Counter()
    current = None
    for block in _word_blocks(body):
        is_paragraph = block.tag == W + "p"
        text = _paragraph_text(block) if is_paragraph else ""
        style = _style(block) if is_paragraph else ""
        if is_paragraph and _is_contents(style, text):
            reading_cover = False
            continue

        heading_text = " ".join(text.split()) if HEADING_STYLE.fullmatch(style) else ""
        clause = CLAUSE.fullmatch(heading_text)
        annex = ANNEX.fullmatch(heading_text)
        if current is None:
            if clause or annex or heading_text.casefold() in {"foreword", "introduction"}:
                specification = _read_metadata(cover_text)
            else:
                if reading_cover:
                    cover_text.extend(_paragraph_text(p) for p in block.iter(W + "p"))
                continue

        if heading_text:
            number, title, annex_status = None, heading_text, None
            if annex:
                number, annex_status, title = annex.groups()
                if annex_status:
                    annex_status = annex_status.lower()
            elif clause:
                number, title = clause.groups()
            occurrences[number] += 1
            current = Section(
                **specification.model_dump(),
                section_number=number,
                section_title=title,
                level=number.count(".") + 1 if number else 1,
                parent_section_number=(number.rpartition(".")[0] or None) if number else None,
                annex_status=annex_status,
                section_occurrence=occurrences[number],
                blocks=[],
            )
            sections.append(current)
        elif not is_paragraph:
            caption = None
            if current.blocks and isinstance(previous := current.blocks[-1], Paragraph):
                if TABLE_CAPTION.match(previous.text):
                    caption = current.blocks.pop().text
            current.blocks.append(_read_table(block, caption))
        elif text:
            current.blocks.append(Paragraph(text=text))

    if not sections:
        raise ValueError(f"No styled 3GPP clause headings found in {path.name!r}.")
    return sections
