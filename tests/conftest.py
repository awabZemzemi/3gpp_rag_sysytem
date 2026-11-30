from pathlib import Path
from zipfile import ZipFile

import pytest

WORD_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def write_docx(path: Path, body: str) -> Path:
    document = f'<w:document xmlns:w="{WORD_NS}"><w:body>{body}</w:body></w:document>'
    with ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", document)
        archive.writestr("word/header1.xml", "HEADER_SENTINEL")
        archive.writestr("word/footer1.xml", "FOOTER_SENTINEL")
    return path


@pytest.fixture
def word_document(tmp_path: Path) -> Path:
    return write_docx(
        tmp_path / "source.docx",
        """
        <w:tbl><w:tr><w:tc>
          <w:p><w:r><w:t>3GPP TS 24.501 V18.14.0 (2026-09)</w:t></w:r></w:p>
          <w:p><w:r><w:t>(Release 18)</w:t></w:r></w:p>
        </w:tc></w:tr></w:tbl>
        <w:p><w:pPr><w:pStyle w:val="TT"/></w:pPr><w:r><w:t>Contents</w:t></w:r></w:p>
        <w:p><w:pPr><w:pStyle w:val="TOC1"/></w:pPr>
          <w:r><w:instrText>TOC</w:instrText><w:t>1 Scope 25</w:t></w:r>
        </w:p>
        <w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>Foreword</w:t></w:r></w:p>
        <w:p><w:r><w:t>Introductory text.</w:t></w:r></w:p>
        <w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr>
          <w:r><w:t>1</w:t><w:tab/><w:t>Scope</w:t></w:r>
        </w:p>
        <w:p><w:r><w:t>5G</w:t><w:noBreakHyphen/></w:r><w:r><w:t>GUTI</w:t></w:r>
          <w:sdt><w:sdtContent><w:r><w:t xml:space="preserve"> and S-NSSAI</w:t></w:r>
          </w:sdtContent></w:sdt><w:r><w:br/><w:t>0x7E</w:t></w:r>
        </w:p>
        <w:p><w:pPr><w:pStyle w:val="TH"/></w:pPr>
          <w:r><w:t>Table 1.1 -1: Identifiers</w:t></w:r>
        </w:p>
        <w:tbl>
          <w:tblGrid><w:gridCol/><w:gridCol/><w:gridCol/></w:tblGrid>
          <w:tr><w:trPr><w:tblHeader/></w:trPr>
            <w:tc><w:tcPr><w:gridSpan w:val="2"/></w:tcPr>
              <w:p><w:r><w:t>Identifier</w:t></w:r></w:p>
            </w:tc>
            <w:tc><w:p><w:r><w:t>Encoding</w:t></w:r></w:p></w:tc>
          </w:tr>
          <w:tr><w:trPr><w:gridBefore w:val="1"/></w:trPr>
            <w:tc><w:tcPr><w:vMerge w:val="restart"/></w:tcPr>
              <w:p><w:r><w:t>Type X</w:t></w:r></w:p>
            </w:tc>
            <w:tc><w:p><w:r><w:t>Octet 1</w:t></w:r></w:p>
              <w:tbl><w:tr><w:tc><w:p><w:r><w:t>bit 8</w:t></w:r></w:p></w:tc></w:tr></w:tbl>
              <w:p><w:r><w:t>Octet 2</w:t></w:r></w:p>
            </w:tc>
          </w:tr>
          <w:tr><w:trPr><w:gridBefore w:val="1"/><w:gridAfter w:val="1"/></w:trPr>
            <w:tc><w:tcPr><w:vMerge/></w:tcPr><w:p/></w:tc>
          </w:tr>
        </w:tbl>
        <w:p><w:r><w:t>NOTE: </w:t><w:instrText>REF hidden</w:instrText>
          <w:t>See clause 1.1a.</w:t></w:r>
        </w:p>
        <w:p><w:pPr><w:pStyle w:val="H2"/></w:pPr><w:r><w:t>1.1a Detail</w:t></w:r></w:p>
        <w:p><w:r><w:t>First clause.</w:t></w:r></w:p>
        <w:p><w:pPr><w:pStyle w:val="Heading2"/></w:pPr>
          <w:r><w:t>1.1a Additional detail</w:t></w:r>
        </w:p>
        <w:p><w:r><w:t>Second clause.</w:t></w:r></w:p>
        <w:p><w:pPr><w:pStyle w:val="Heading8"/></w:pPr>
          <w:r><w:t>Annex A (normative):</w:t><w:br/><w:t>Examples</w:t></w:r>
        </w:p>
        <w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr>
          <w:r><w:t>A.1 Annex detail</w:t></w:r>
        </w:p>
        <w:p><w:r><w:t>Annex content.</w:t></w:r></w:p>
        """,
    )
