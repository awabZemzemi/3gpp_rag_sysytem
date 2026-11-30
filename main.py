import argparse
import json
import sys
from collections.abc import Iterable
from pathlib import Path
from statistics import mean, median
from tempfile import TemporaryDirectory

from pydantic import BaseModel

from src.ingestion.chunker import DEFAULT_MAX_CHARS, DEFAULT_OVERLAP_CHARS, chunk_sections
from src.ingestion.parser import parse_document


def _write_json(path: Path, records: Iterable[BaseModel]) -> None:
    with path.open("w", encoding="utf-8") as output:
        output.write("[\n")
        for index, record in enumerate(records):
            if index:
                output.write(",\n")
            json.dump(record.model_dump(mode="json"), output, ensure_ascii=False)
        output.write("\n]\n")


def _ingest(argv: list[str]) -> None:
    cli = argparse.ArgumentParser(
        description="Ingest a 3GPP Word specification into JSON.",
        epilog="Use index --help, search --help, route --help or ask --help for RAG commands.",
    )
    cli.add_argument("document", type=Path, help="path to the 3GPP .docx file")
    cli.add_argument("--output-dir", type=Path, default=Path("data/processed"))
    cli.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS)
    cli.add_argument("--overlap-chars", type=int, default=DEFAULT_OVERLAP_CHARS)
    cli.add_argument("--expect-specification", help="expected cover identifier, e.g. 'TS 24.501'")
    cli.add_argument("--expect-version", help="expected cover version, e.g. '18.14.0'")
    cli.add_argument("--expect-release", type=int, help="expected cover release, e.g. 18")
    args = cli.parse_args(argv)

    try:
        sections = parse_document(args.document)
        source = sections[0]
        expected = (
            ("specification", args.expect_specification, source.specification_id),
            ("version", args.expect_version, source.version),
            ("release", args.expect_release, source.release),
        )
        for label, requested, actual in expected:
            if requested is not None and requested != actual:
                raise ValueError(
                    f"Expected {label} {requested!r}, but the cover states {actual!r}."
                )

        chunks = chunk_sections(sections, args.max_chars, args.overlap_chars)
        slug = source.specification_id.lower().replace(" ", "-")
        stem = f"{slug}-r{source.release}-v{source.version}"
        sections_path = args.output_dir / f"{stem}-sections.json"
        chunks_path = args.output_dir / f"{stem}-chunks.json"
        args.output_dir.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=args.output_dir) as staging:
            staged_sections = Path(staging) / sections_path.name
            staged_chunks = Path(staging) / chunks_path.name
            _write_json(staged_sections, sections)
            _write_json(staged_chunks, chunks)
            staged_sections.replace(sections_path)
            staged_chunks.replace(chunks_path)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))

    print(f"{source.specification_id} V{source.version} (Release {source.release})")
    print(f"Sections: {len(sections):,} → {sections_path}")
    print(f"Chunks:   {len(chunks):,} → {chunks_path}")
    if chunks:
        sizes = [len(chunk.text) for chunk in chunks]
        over = sum(size > args.max_chars for size in sizes)
        print(
            f"Chunk characters: min {min(sizes):,}, median {median(sizes):,.0f}, "
            f"mean {mean(sizes):,.1f}, max {max(sizes):,}; above target: {over:,}"
        )


def main() -> None:
    argv = sys.argv[1:]
    if argv and argv[0] in {"index", "search", "route", "ask"}:
        from src.retrieval.cli import run

        run(argv[0], argv[1:])
    else:
        _ingest(argv)


if __name__ == "__main__":
    main()
