from pathlib import Path
from click.testing import CliRunner

from landrop.cli import main


def test_init_creates_dir(tmp_path: Path):
    runner = CliRunner()
    shared = tmp_path / "shared"
    res = runner.invoke(main, ["init", "--dir", str(shared)])
    assert res.exit_code == 0
    assert shared.exists()


def test_drop_copies_file(tmp_path: Path):
    src = tmp_path / "hello.txt"
    src.write_text("hi", encoding="utf-8")
    dest = tmp_path / "box"

    runner = CliRunner()
    res = runner.invoke(main, ["drop", str(src), "--to", str(dest)])
    assert res.exit_code == 0
    assert (dest / "hello.txt").read_text(encoding="utf-8") == "hi"

