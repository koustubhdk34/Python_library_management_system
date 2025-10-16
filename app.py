from __future__ import annotations

from typing import Optional

from library.library import Library


def prompt(msg: str) -> str:
    return input(msg).strip()


def menu() -> None:
    lib = Library()
    actions = {
        "1": ("List books", lambda: list_books(lib)),
        "2": ("Add book", lambda: add_book(lib)),
        "3": ("Search books", lambda: search_books(lib)),
        "4": ("List members", lambda: list_members(lib)),
        "5": ("Register member", lambda: register_member(lib)),
        "6": ("Checkout book", lambda: checkout(lib)),
        "7": ("Return book", lambda: return_book(lib)),
        "8": ("List active loans", lambda: list_loans(lib, False)),
        "9": ("List all loans", lambda: list_loans(lib, True)),
        "0": ("Exit", None),
    }

    while True:
        print("\n=== Library Management ===")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        choice = prompt("Choose an option: ")
        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if not action:
            print("Invalid choice.")
            continue
        try:
            handler = action[1]
            if handler:
                handler()
        except Exception as ex:  # simple CLI: show error and continue
            print(f"Error: {ex}")


def list_books(lib: Library) -> None:
    books = lib.list_books()
    if not books:
        print("No books in catalog.")
        return
    print("\nBooks:")
    for b in books:
        print(f"- {b.id} | {b.title} by {b.author} ({b.year}) | avail {b.copies_available}/{b.copies_total}")


def add_book(lib: Library) -> None:
    title = prompt("Title: ")
    author = prompt("Author: ")
    year = int(prompt("Year: "))
    copies = int(prompt("Copies: "))
    book = lib.add_book(title, author, year, copies)
    print(f"Added book {book.id}")


def search_books(lib: Library) -> None:
    q = prompt("Search query: ")
    results = lib.search_books(q)
    if not results:
        print("No matches.")
        return
    print("Matches:")
    for b in results:
        print(f"- {b.id} | {b.title} by {b.author} ({b.year}) | avail {b.copies_available}/{b.copies_total}")


def list_members(lib: Library) -> None:
    members = lib.list_members()
    if not members:
        print("No members registered.")
        return
    print("\nMembers:")
    for m in members:
        print(f"- {m.id} | {m.name} <{m.email}> | joined {m.joined_at}")


def register_member(lib: Library) -> None:
    name = prompt("Name: ")
    email = prompt("Email: ")
    m = lib.register_member(name, email)
    print(f"Registered member {m.id}")


def checkout(lib: Library) -> None:
    book_id = prompt("Book ID: ")
    member_id = prompt("Member ID: ")
    days_raw = prompt("Loan days [14]: ") or "14"
    loan = lib.checkout_book(book_id, member_id, int(days_raw))
    print(f"Loan created {loan.id}, due {loan.due_date}")


def return_book(lib: Library) -> None:
    loan_id = prompt("Loan ID: ")
    loan = lib.return_book(loan_id)
    print(f"Loan {loan.id} returned at {loan.returned_date}")


def list_loans(lib: Library, include_returned: bool) -> None:
    loans = lib.list_loans(include_returned=include_returned)
    if not loans:
        print("No loans.")
        return
    print("\nLoans:")
    for l in loans:
        status = "returned" if l.returned_date else "active"
        print(f"- {l.id} | book={l.book_id} | member={l.member_id} | due={l.due_date} | {status}")


if __name__ == "__main__":
    menu()


