from pathlib import Path

import pytest

from src.ingestion.chunker import chunk_sections
from src.ingestion.parser import parse_document
from src.ingestion.schemas import Paragraph, Section, Table, TableCell, TableRow


def make_section(*blocks: Paragraph | Table) -> Section:
    return Section(
        specification_id="TS 24.501",
        release=18,
        version="18.14.0",
        section_number="6.2.4.2a",
        section_title="Sample subclause",
        level=4,
        section_occurrence=1,
        blocks=list(blocks),
    )


def make_table(*rows: str) -> Table:
    return Table(
        caption="Table 1.1: Sample",
        column_count=1,
        rows=[
            TableRow(
                is_header=index == 0,
                cells=[TableCell(column=0, blocks=[Paragraph(text=text)])],
            )
            for index, text in enumerate(rows)
        ],
    )


def test_preserves_identifiers_and_configurable_overlap() -> None:
    section = make_section(Paragraph(text="aaa bbb ccc 5GMM-REGISTERED eee fff ggg"))
    chunks = chunk_sections([section], max_chars=23, overlap_chars=3)
    assert [chunk.text for chunk in chunks] == [
        "aaa bbb ccc",
        "ccc 5GMM-REGISTERED eee",
        "eee fff ggg",
    ]
    disjoint = chunk_sections([section], max_chars=23, overlap_chars=0)
    assert " ".join(chunk.text for chunk in disjoint) == section.blocks[0].text


def test_large_overlap_always_advances_and_long_tokens_are_preserved() -> None:
    section = make_section(Paragraph(text="one two three extraordinary-identifier last"))
    chunks = chunk_sections([section], max_chars=9, overlap_chars=8)
    assert [chunk.text for chunk in chunks] == [
        "one two",
        "two three",
        "extraordinary-identifier",
        "last",
    ]


def test_prefers_paragraph_boundaries() -> None:
    section = make_section(Paragraph(text="aaa bbb ccc"), Paragraph(text="ddd eee fff"))
    chunks = chunk_sections([section], max_chars=17, overlap_chars=0)
    assert [chunk.text for chunk in chunks] == ["aaa bbb ccc", "ddd eee fff"]


def test_small_tables_remain_together_and_in_order() -> None:
    table = make_table("Header", "A", "B")
    section = make_section(Paragraph(text="Before"), table, Paragraph(text="After"))
    chunks = chunk_sections([section], max_chars=100, overlap_chars=5)
    assert [chunk.text for chunk in chunks] == [
        "Before",
        "Table 1.1: Sample\n| Header |\n| A |\n| B |",
        "After",
    ]


def test_large_tables_split_between_rows_and_repeat_header() -> None:
    section = make_section(make_table("Header", "First row", "Second row", "Third row"))
    chunks = chunk_sections([section], max_chars=44, overlap_chars=10)
    assert [chunk.text for chunk in chunks] == [
        f"Table 1.1: Sample\n| Header |\n| {row} |"
        for row in ("First row", "Second row", "Third row")
    ]
    assert all(len(chunk.text) <= 44 for chunk in chunks)


def test_oversized_table_row_stays_intact() -> None:
    data = "0x7E " * 30 + "0x7F"
    section = make_section(make_table("Header", data, "Short row"))
    chunks = chunk_sections([section], max_chars=44, overlap_chars=0)
    assert [chunk.text for chunk in chunks] == [
        "Table 1.1: Sample\n| Header |",
        f"Table 1.1: Sample\n| {data} |",
        "Table 1.1: Sample\n| Header |\n| Short row |",
    ]


def test_ids_are_deterministic_and_metadata_stays_with_its_section(word_document: Path) -> None:
    sections = parse_document(word_document)
    chunks = chunk_sections(sections)
    assert chunks == chunk_sections(sections)
    assert len({chunk.chunk_id for chunk in chunks}) == len(chunks)
    duplicate_clauses = [chunk for chunk in chunks if chunk.section_number == "1.1a"]
    assert [(c.section_occurrence, c.chunk_index, c.text) for c in duplicate_clauses] == [
        (1, 1, "First clause."),
        (2, 1, "Second clause."),
    ]
    assert {chunk.section_title for chunk in duplicate_clauses} == {"Detail", "Additional detail"}
    assert all(
        (chunk.specification_id, chunk.release, chunk.version) == ("TS 24.501", 18, "18.14.0")
        for chunk in chunks
    )
    assert all(chunk.section_number != "A" for chunk in chunks)


@pytest.mark.parametrize("max_chars, overlap_chars", [(0, 0), (10, 10), (10, -1)])
def test_rejects_invalid_chunk_settings(max_chars: int, overlap_chars: int) -> None:
    with pytest.raises(ValueError, match="overlap_chars"):
        chunk_sections([], max_chars, overlap_chars)
