# Library Management System

A simple Python-based Library Management System developed for the Kinetrexa Software Private Limited Python Development Internship.

## Internship Task

**Task 2: Library Management System**

The application manages books, members, and book issue/return records using Python, Object-Oriented Programming, JSON file handling, search functionality, and exception handling.

## Features

- Add Book
- View All Books
- Search Book by title or author
- Add Member
- View All Members
- Issue Book
- Return Book
- Persistent data storage using JSON
- Exception handling
- Object-Oriented Programming
- Modular project structure

## Project Structure

```text
Library-Management-System/
│
├── main.py
├── book.py
├── member.py
├── library.py
├── library.json
├── README.md
├── Project_Report.pdf
└── .gitignore
```

## Technologies Used

- Python 3
- JSON
- Object-Oriented Programming
- File Handling
- Exception Handling

No external Python packages are required.

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

5. Follow the menu displayed in the terminal.

## Application Menu

```text
1. Add Book
2. Show All Books
3. Search Book
4. Add Member
5. Show All Members
6. Issue Book
7. Return Book
8. Exit
```

## Data Storage

The application stores all books and members in `library.json`.

The file is automatically updated when books or members are added and when books are issued or returned.

## Error Handling

The project handles:

- Duplicate book IDs
- Duplicate member IDs
- Missing books
- Missing members
- Issuing an already issued book
- Returning a book that is not issued
- Missing JSON file
- Corrupted JSON data
- File writing errors

## OOP Design

The project uses three main classes:

### Book

Stores:

- Book ID
- Title
- Author
- Issue status
- Member who issued the book

### Member

Stores:

- Member ID
- Member name

### Library

Manages:

- Books
- Members
- Search
- Issue and return operations
- JSON storage
- Loading and saving data

## Author

**Kartik Bhatnagar**

Python Development Internship  
Kinetrexa Software Private Limited
