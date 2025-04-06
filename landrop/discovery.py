from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Peer:
    name: str
    address: str
    port: int


class Discovery:
    """Stub for LAN peer discovery.

    A real impl would use mDNS/zeroconf. We keep it minimal here to
    outline interfaces the rest of the app can rely on for testing.
    """

    def __init__(self, service: str = "_landrop._tcp.local.") -> None:
        self.service = service

    def list_peers(self) -> list[Peer]:
        # Placeholder: return empty until we wire zeroconf
        return []

    def resolve(self, name: str) -> Optional[Peer]:
        for p in self.list_peers():
            if p.name == name:
                return p
        return None

