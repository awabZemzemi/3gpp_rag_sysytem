from pathlib import Path

import pytest
from conftest import write_docx

from src.ingestion.parser import parse_document
from src.ingestion.schemas import Paragraph, Table


def test_preserves_clause_hierarchy_and_source_metadata(word_document: Path) -> None:
    sections = parse_document(word_document)
    assert [s.section_number for s in sections] == [None, "1", "1.1a", "1.1a", "A", "A.1"]
    assert [s.section_title for s in sections] == [
        "Foreword",
        "Scope",
        "Detail",
        "Additional detail",
        "Examples",
        "Annex detail",
    ]
    assert [s.parent_section_number for s in sections] == [None, None, "1", "1", None, "A"]
    assert [s.level for s in sections] == [1, 1, 2, 2, 1, 2]
    assert [s.section_occurrence for s in sections[2:4]] == [1, 2]
    assert sections[4].annex_status == "normative"
    assert sections[4].blocks == []
    assert {(s.specification_id, s.release, s.version) for s in sections} == {
        ("TS 24.501", 18, "18.14.0")
    }


def test_preserves_paragraphs_and_tables_in_order(word_document: Path) -> None:
    _, scope, *_ = parse_document(word_document)
    first, table, last = scope.blocks
    assert first == Paragraph(text="5G\u2011GUTI and S-NSSAI\n0x7E")
    assert last == Paragraph(text="NOTE: See clause 1.1a.")
    assert isinstance(table, Table)
    assert table.caption == "Table 1.1 -1: Identifiers"
    assert table.column_count == 3
    assert [row.is_header for row in table.rows] == [True, False, False]
    assert [(cell.column, cell.span) for cell in table.rows[0].cells] == [(0, 2), (2, 1)]
    assert table.rows[1].cells[0].column == 1
    assert table.rows[1].cells[0].vertical_merge == "restart"
    assert table.rows[2].cells[0].vertical_merge == "continue"
    first_cell_paragraph, nested, last_cell_paragraph = table.rows[1].cells[1].blocks
    assert first_cell_paragraph == Paragraph(text="Octet 1")
    assert isinstance(nested, Table)
    assert nested.rows[0].cells[0].blocks == [Paragraph(text="bit 8")]
    assert last_cell_paragraph == Paragraph(text="Octet 2")


def test_ignores_cover_contents_and_page_furniture(word_document: Path) -> None:
    text = " ".join(section.model_dump_json() for section in parse_document(word_document))
    for excluded in ("1 Scope 25", "Technical Specification", "HEADER_SENTINEL", "FOOTER_SENTINEL"):
        assert excluded not in text


def test_reads_metadata_for_another_specification(tmp_path: Path) -> None:
    path = write_docx(
        tmp_path / "other.docx",
        """
        <w:p><w:r><w:t>3GPP TS 23.501 V18.12.0 (Release 18)</w:t></w:r></w:p>
        <w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>1 Scope</w:t></w:r></w:p>
        <w:p><w:r><w:t>Scope text.</w:t></w:r></w:p>
        """,
    )
    (scope,) = parse_document(path)
    assert (scope.specification_id, scope.release, scope.version) == ("TS 23.501", 18, "18.12.0")


def test_missing_release_is_not_inferred_from_the_version(tmp_path: Path) -> None:
    path = write_docx(
        tmp_path / "unlabeled.docx",
        """
        <w:p><w:r><w:t>3GPP TS 24.501 V18.14.0</w:t></w:r></w:p>
        <w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>1 Scope</w:t></w:r></w:p>
        """,
    )
    with pytest.raises(ValueError, match="cover must identify"):
        parse_document(path)


@pytest.mark.parametrize(
    "name, message", [("sample.pdf", "Expected"), ("sample.docx", "Cannot read")]
)
def test_rejects_unreadable_inputs(tmp_path: Path, name: str, message: str) -> None:
    path = tmp_path / name
    path.write_bytes(b"invalid document")
    with pytest.raises(ValueError, match=message):
        parse_document(path)
