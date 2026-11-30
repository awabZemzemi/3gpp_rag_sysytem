import re
from bisect import bisect_left, bisect_right
from collections.abc import Iterable, Iterator
from itertools import takewhile

from .schemas import Chunk, Paragraph, Section, Table, TableRow

DEFAULT_MAX_CHARS = 1800
DEFAULT_OVERLAP_CHARS = 200


def _split_prose(text: str, max_chars: int, overlap_chars: int) -> Iterator[str]:
    words = list(re.finditer(r"\S+", text))
    starts = [word.start() for word in words]
    ends = [word.end() for word in words]
    paragraph_ends = [match.end() for match in re.finditer(r"\S(?=\n\n)", text)]
    start = previous_end = 0
    while start < len(words):
        limit = starts[start] + max_chars
        end = max(start + 1, bisect_right(ends, limit, lo=start))
        if end < len(words):
            # Prefer a paragraph break when it fills most of the available space.
            boundary_index = bisect_right(paragraph_ends, ends[end - 1]) - 1
            if boundary_index >= 0:
                boundary = paragraph_ends[boundary_index]
                if boundary >= starts[start] + max_chars * 2 // 3:
                    paragraph_end = bisect_right(ends, boundary, lo=start, hi=end)
                    if paragraph_end > previous_end:
                        end = paragraph_end

        yield text[starts[start] : ends[end - 1]]
        if end == len(words):
            break
        # Leave room for at least one new word, even with a large requested overlap.
        earliest = max(ends[end - 1] - overlap_chars, ends[end] - max_chars)
        start = bisect_left(starts, earliest, lo=start + 1, hi=end)
        previous_end = end


def _row_text(row: TableRow, column_count: int) -> str:
    columns = [""] * column_count
    for cell in row.cells:
        parts = []
        for block in cell.blocks:
            if isinstance(block, Paragraph):
                parts.append(block.text)
            else:
                parts.extend(_row_text(nested, block.column_count) for nested in block.rows)
        columns[cell.column] = (
            "\n".join(parts).replace("\\", "\\\\").replace("|", "\\|").replace("\n", "\\n")
        )
    return "| " + " | ".join(columns) + " |"


def _split_table(table: Table, max_chars: int) -> Iterator[str]:
    rows = [_row_text(row, table.column_count) for row in table.rows]
    caption = [table.caption] if table.caption else []
    if not rows:
        yield from caption
        return
    whole = "\n".join([*caption, *rows])
    if len(whole) <= max_chars:
        yield whole
        return

    header_count = sum(1 for _ in takewhile(lambda row: row.is_header, table.rows))
    # Keep all original rows even when a header or an individual row is oversized.
    header = rows[:header_count] if header_count < len(rows) else []
    lines = [*caption, *header]
    size = sum(len(line) + 1 for line in lines) - 1
    for row in rows[len(header) :]:
        if len(lines) > len(caption) and size + len(row) + 1 > max_chars:
            yield "\n".join(lines)
            lines = [*caption, *header]
            size = sum(len(line) + 1 for line in lines) - 1
            if size + len(row) + 1 > max_chars:
                lines = caption.copy()
                size = sum(len(line) + 1 for line in lines) - 1
        lines.append(row)
        size += len(row) + 1
    yield "\n".join(lines)


def _section_texts(section: Section, max_chars: int, overlap_chars: int) -> Iterator[str]:
    prose = []
    for block in section.blocks:
        if isinstance(block, Paragraph):
            prose.append(block.text)
        else:
            yield from _split_prose("\n\n".join(prose), max_chars, overlap_chars)
            prose.clear()
            yield from _split_table(block, max_chars)
    yield from _split_prose("\n\n".join(prose), max_chars, overlap_chars)


def chunk_sections(
    sections: Iterable[Section],
    max_chars: int = DEFAULT_MAX_CHARS,
    overlap_chars: int = DEFAULT_OVERLAP_CHARS,
) -> list[Chunk]:
    """Generate section-local text chunks and preserve native table row boundaries."""
    if not 0 <= overlap_chars < max_chars:
        raise ValueError("Require 0 <= overlap_chars < max_chars.")

    chunks = []
    for section in sections:
        spec_slug = section.specification_id.lower().replace(" ", "-")
        clause = section.section_number or "unnumbered"
        prefix = (
            f"{spec_slug}-r{section.release}-v{section.version}-{clause}"
            f"-s{section.section_occurrence}"
        )
        for index, text in enumerate(_section_texts(section, max_chars, overlap_chars), start=1):
            chunks.append(
                Chunk(
                    specification_id=section.specification_id,
                    release=section.release,
                    version=section.version,
                    section_number=section.section_number,
                    section_title=section.section_title,
                    section_occurrence=section.section_occurrence,
                    chunk_id=f"{prefix}-c{index:04d}",
                    chunk_index=index,
                    text=text,
                )
            )
    return chunks
