from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class Specification(BaseModel):
    specification_id: str
    release: int = Field(gt=0)
    version: str


class Paragraph(BaseModel):
    kind: Literal["paragraph"] = "paragraph"
    text: str


class TableCell(BaseModel):
    # The grid column is zero-based, including any omitted cells at the row's start.
    column: int = Field(ge=0)
    span: int = Field(default=1, ge=1)
    vertical_merge: Literal["restart", "continue"] | None = None
    blocks: list[Paragraph | Table]


class TableRow(BaseModel):
    is_header: bool = False
    cells: list[TableCell]


class Table(BaseModel):
    kind: Literal["table"] = "table"
    caption: str | None = None
    column_count: int = Field(ge=0)
    rows: list[TableRow]


class Section(Specification):
    section_number: str | None
    section_title: str
    level: int = Field(ge=1)
    parent_section_number: str | None = None
    annex_status: Literal["informative", "normative"] | None = None
    section_occurrence: int = Field(ge=1)
    blocks: list[Paragraph | Table]


class Chunk(Specification):
    section_number: str | None
    section_title: str
    section_occurrence: int = Field(ge=1)
    chunk_id: str
    chunk_index: int = Field(ge=1)
    text: str = Field(min_length=1)
