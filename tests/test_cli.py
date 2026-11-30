import json
import subprocess
import sys
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "main.py"


def test_cli_writes_utf8_json_and_preserves_metadata(word_document: Path, tmp_path: Path) -> None:
    output_dir = tmp_path / "output"
    result = subprocess.run(
        [sys.executable, str(MAIN), str(word_document), "--output-dir", str(output_dir)],
        check=True,
        capture_output=True,
        text=True,
    )
    sections_path = output_dir / "ts-24.501-r18-v18.14.0-sections.json"
    chunks_path = output_dir / "ts-24.501-r18-v18.14.0-chunks.json"
    sections = json.loads(sections_path.read_text(encoding="utf-8"))
    raw = chunks_path.read_text(encoding="utf-8")
    chunks = json.loads(raw)
    assert "5G\u2011GUTI" in raw
    assert "Sections: 6" in result.stdout
    assert len(sections) == 6
    assert {c["version"] for c in chunks} == {"18.14.0"}
    assert all(c["chunk_id"].startswith("ts-24.501-r18-v18.14.0-") for c in chunks)


def test_cli_rejects_an_unexpected_version(word_document: Path, tmp_path: Path) -> None:
    output_dir = tmp_path / "unwritten"
    result = subprocess.run(
        [
            sys.executable,
            str(MAIN),
            str(word_document),
            "--output-dir",
            str(output_dir),
            "--expect-version",
            "0.0.0",
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "the cover states '18.14.0'" in result.stderr
    assert not output_dir.exists()
