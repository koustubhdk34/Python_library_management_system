from __future__ import annotations

from typing import Dict, List, Optional

from .models import Book, Member, Loan
from .storage import JsonStorage


class Library:
    def __init__(self, storage: Optional[JsonStorage] = None) -> None:
        self.storage = storage or JsonStorage()
        self.books, self.members, self.loans = self.storage.load()

    # ---------- Books ----------
    def add_book(self, title: str, author: str, year: int, copies: int = 1) -> Book:
        book = Book.create(title=title, author=author, year=year, copies=copies)
        self.books[book.id] = book
        self.storage.save(self.books, self.members, self.loans)
        return book

    def list_books(self) -> List[Book]:
        return list(self.books.values())

    def search_books(self, query: str) -> List[Book]:
        q = query.lower().strip()
        return [
            b for b in self.books.values()
            if q in b.title.lower() or q in b.author.lower()
        ]

    # ---------- Members ----------
    def register_member(self, name: str, email: str) -> Member:
        member = Member.create(name=name, email=email)
        self.members[member.id] = member
        self.storage.save(self.books, self.members, self.loans)
        return member

    def list_members(self) -> List[Member]:
        return list(self.members.values())

    # ---------- Loans ----------
    def checkout_book(self, book_id: str, member_id: str, loan_days: int = 14) -> Loan:
        if book_id not in self.books:
            raise ValueError("Book not found")
        if member_id not in self.members:
            raise ValueError("Member not found")
        book = self.books[book_id]
        if book.copies_available <= 0:
            raise ValueError("No copies available")
        loan = Loan.create(book_id=book_id, member_id=member_id, loan_days=loan_days)
        self.loans[loan.id] = loan
        book.copies_available -= 1
        self.storage.save(self.books, self.members, self.loans)
        return loan

    def return_book(self, loan_id: str) -> Loan:
        if loan_id not in self.loans:
            raise ValueError("Loan not found")
        loan = self.loans[loan_id]
        if loan.returned_date is not None:
            raise ValueError("Loan already returned")
        loan.mark_returned()
        # increment available copies
        if loan.book_id in self.books:
            self.books[loan.book_id].copies_available += 1
        self.storage.save(self.books, self.members, self.loans)
        return loan

    def list_loans(self, include_returned: bool = False) -> List[Loan]:
        loans = list(self.loans.values())
        if include_returned:
            return loans
        return [l for l in loans if l.returned_date is None]


