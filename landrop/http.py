from __future__ import annotations

import http.server
import socketserver
from pathlib import Path


class DropRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, directory: str | None = None, **kwargs):
        # Serve from shared directory
        super().__init__(*args, directory=directory, **kwargs)


def serve(shared: Path, port: int = 8765) -> None:
    shared.mkdir(parents=True, exist_ok=True)
    handler = lambda *a, **k: DropRequestHandler(*a, directory=str(shared), **k)
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"Serving {shared} at http://localhost:{port}")
        httpd.serve_forever()

