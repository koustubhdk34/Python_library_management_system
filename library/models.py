from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import date, datetime, timedelta
from typing import Optional, Dict, Any
from uuid import uuid4


def generate_id(prefix: str) -> str:
    return f"{prefix}_{uuid4().hex[:8]}"


@dataclass
class Book:
    id: str
    title: str
    author: str
    year: int
    copies_total: int
    copies_available: int

    @staticmethod
    def create(title: str, author: str, year: int, copies: int) -> "Book":
        return Book(
            id=generate_id("book"),
            title=title,
            author=author,
            year=year,
            copies_total=copies,
            copies_available=copies,
        )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Book":
        return Book(**data)


@dataclass
class Member:
    id: str
    name: str
    email: str
    joined_at: str = field(default_factory=lambda: datetime.utcnow().isoformat(timespec="seconds"))

    @staticmethod
    def create(name: str, email: str) -> "Member":
        return Member(id=generate_id("mem"), name=name, email=email)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Member":
        return Member(**data)


@dataclass
class Loan:
    id: str
    book_id: str
    member_id: str
    checkout_date: str
    due_date: str
    returned_date: Optional[str] = None

    @staticmethod
    def create(book_id: str, member_id: str, loan_days: int = 14) -> "Loan":
        now = datetime.utcnow()
        due = now + timedelta(days=loan_days)
        return Loan(
            id=generate_id("loan"),
            book_id=book_id,
            member_id=member_id,
            checkout_date=now.isoformat(timespec="seconds"),
            due_date=due.isoformat(timespec="seconds"),
        )

    def mark_returned(self) -> None:
        self.returned_date = datetime.utcnow().isoformat(timespec="seconds")

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Loan":
        return Loan(**data)


