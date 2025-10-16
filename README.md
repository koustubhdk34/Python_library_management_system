# Simple Library Management System (Python-only)

A minimal, Python-only CLI library management system. Data is stored locally in a JSON file, no external databases or frameworks required.

## Features
- Add and list books (tracks total and available copies)
- Register and list members
- Search books by title or author
- Checkout and return books (creates loan records, due dates)
- View active loans or all loans

## Requirements
- Python 3.8+
- No external packages

## Project Structure
```
.
├─ app.py                  # CLI entry point
└─ library/
   ├─ __init__.py
   ├─ models.py            # Dataclasses: Book, Member, Loan
   ├─ storage.py           # JSON storage
   └─ library.py           # Library service with core operations
```

Runtime data is saved at `data/library.json` and created automatically on first run.

## Usage
On Windows PowerShell:
```powershell
python .\app.py
```
On macOS/Linux:
```bash
python3 app.py
```

Follow the on-screen menu to manage books, members, and loans.

### Common Operations
- Add a book: option 2 → enter title, author, year, copies
- Register a member: option 5 → enter name, email
- Checkout a book: option 6 → provide book ID and member ID
- Return a book: option 7 → provide loan ID

## Notes
- All times are stored in UTC ISO format.
- This is a simple educational project; there is no authentication or concurrency control.
- If you want to reset data, delete the `data/library.json` file.

## License
MIT
