import os
import sys
import time
from pathlib import Path
import click
from .http import serve


@click.group()
def main():
    """Lan Dropbox — quick LAN file drop."""


@main.command()
@click.option("--dir", "shared_dir", type=click.Path(file_okay=False, path_type=Path), default=Path("./shared"))
def init(shared_dir: Path):
    """Initialize local shared directory."""
    shared_dir.mkdir(parents=True, exist_ok=True)
    (shared_dir / ".keep").write_text("", encoding="utf-8")
    click.echo(f"Initialized shared dir at {shared_dir.resolve()}")


@main.command()
@click.argument("file", type=click.Path(exists=True, dir_okay=False, path_type=Path))
@click.option("--to", "dest", type=click.Path(file_okay=False, path_type=Path), default=Path("./shared"))
def drop(file: Path, dest: Path):
    """Copy FILE into the shared directory (simulating a drop)."""
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / file.name
    data = file.read_bytes()
    target.write_bytes(data)
    click.echo(f"Dropped {file.name} -> {target}")


@main.command()
@click.option("--dir", "shared_dir", type=click.Path(file_okay=False, path_type=Path), default=Path("./shared"))
def ls(shared_dir: Path):
    """List files in shared directory."""
    if not shared_dir.exists():
        click.echo("(empty)")
        return
    files = sorted(p.name for p in shared_dir.iterdir() if p.is_file())
    for name in files:
        click.echo(name)


@main.command()
@click.option("--dir", "shared_dir", type=click.Path(file_okay=False, path_type=Path), default=Path("./shared"))
@click.option("--port", type=int, default=8765)
def serve_http(shared_dir: Path, port: int):
    """Serve shared directory over HTTP (basic static)."""
    serve(shared_dir, port)

if __name__ == "__main__":
    main()
