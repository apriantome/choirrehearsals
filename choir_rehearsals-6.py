# === Stage 6: Генерация идентификаторов ===
# Project: ChoirRehearsals
from __future__ import annotations

from datetime import datetime
from pathlib import Path

PROJECT_PREFIX = "CHOIR"


def _make_unique_id(base: str, counter: int) -> str:
    return f"{PROJECT_PREFIX}-{base}-{counter:04d}"


class IdManager:
    """Assigns unique identifiers with a project prefix and collision check."""

    def __init__(self, prefix: str = PROJECT_PREFIX, source: Path | None = None) -> None:
        self.prefix = prefix
        self._used: set[str] = set()
        self._counter = 0
        self.source = source

    def _load_existing(self) -> None:
        if self.source is None:
            return
        for line in self.source.read_text().splitlines():
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                self._used.add(stripped)

    def is_available(self, candidate: str) -> bool:
        return candidate not in self._used

    def next_id(self, base: str) -> str:
        if self.source is not None:
            self._load_existing()
        while True:
            candidate = _make_unique_id(base, self._counter)
            self._counter += 1
            if self.is_available(candidate):
                self._used.add(candidate)
                return candidate

    def consume(self, identifier: str) -> None:
        if identifier in self._used:
            raise ValueError(f"Duplicate identifier: {identifier}")
        self._used.add(identifier)


def build_singer_id(manager: IdManager, name: str, role: str, phone: str, joined: datetime) -> str:
    base = f"{name}-{role}-{phone}"
    return manager.next_id(base)
