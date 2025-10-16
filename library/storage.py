from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any, Tuple

from .models import Book, Member, Loan


class JsonStorage:
    """Simple JSON file storage for books, members, and loans."""

    def __init__(self, file_path: str = "data/library.json") -> None:
        self.file_path = Path(file_path)
        # Ensure directory exists
        if self.file_path.parent and not self.file_path.parent.exists():
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
        # Initialize file if missing
        if not self.file_path.exists():
            self._initialize_empty()

    def _initialize_empty(self) -> None:
        empty = {"books": {}, "members": {}, "loans": {}}
        self.file_path.write_text(json.dumps(empty, indent=2))

    def load(self) -> Tuple[Dict[str, Book], Dict[str, Member], Dict[str, Loan]]:
        raw = json.loads(self.file_path.read_text() or "{}")
        books = {k: Book.from_dict(v) for k, v in raw.get("books", {}).items()}
        members = {k: Member.from_dict(v) for k, v in raw.get("members", {}).items()}
        loans = {k: Loan.from_dict(v) for k, v in raw.get("loans", {}).items()}
        return books, members, loans

    def save(self, books: Dict[str, Book], members: Dict[str, Member], loans: Dict[str, Loan]) -> None:
        data: Dict[str, Any] = {
            "books": {bid: b.to_dict() for bid, b in books.items()},
            "members": {mid: m.to_dict() for mid, m in members.items()},
            "loans": {lid: l.to_dict() for lid, l in loans.items()},
        }
        self.file_path.write_text(json.dumps(data, indent=2))


