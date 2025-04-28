from __future__ import annotations

from pathlib import Path


def save_bytes(shared: Path, name: str, data: bytes) -> Path:
    shared.mkdir(parents=True, exist_ok=True)
    dest = shared / name
    dest.write_bytes(data)
    return dest

