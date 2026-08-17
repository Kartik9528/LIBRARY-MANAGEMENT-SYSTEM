import json
from book import Book
from member import Member


class Library:

    def __init__(self):
        self.books = []
        self.members = []
        self.load_data()

    # ---------------- ADD BOOK ----------------

    def add_book(self):
        try:
            book_id = input("Enter book ID: ")

            if self.find_book(book_id):
                print("Book with this ID already exists.")
                return

            title = input("Enter book title: ")
            author = input("Enter author name: ")

            book = Book(book_id, title, author)

            self.books.append(book)
            self.save_data()

            print("Book added successfully!")

        except Exception as e:
            print("Error:", e)

    # ---------------- SHOW BOOKS ----------------

    def show_books(self):

        if not self.books:
            print("No books available.")
            return

        print("\n========== BOOKS ==========")

        for book in self.books:
            book.show_details()

    # ---------------- SEARCH BOOK ----------------

    def search_book(self):

        keyword = input("Enter book title or author: ").lower()

        found = False

        for book in self.books:

            if (keyword in book.title.lower()
                    or keyword in book.author.lower()):

                book.show_details()
                found = True

        if not found:
            print("No book found.")

    # ---------------- ADD MEMBER ----------------

    def add_member(self):

        member_id = input("Enter member ID: ")

        if self.find_member(member_id):
            print("Member with this ID already exists.")
            return

        name = input("Enter member name: ")

        member = Member(member_id, name)

        self.members.append(member)

        self.save_data()

        print("Member added successfully!")

    # ---------------- SHOW MEMBERS ----------------

    def show_members(self):

        if not self.members:
            print("No members found.")
            return

        print("\n========== MEMBERS ==========")

        for member in self.members:
            member.show_details()

    # ---------------- ISSUE BOOK ----------------

    def issue_book(self):

        book_id = input("Enter book ID: ")
        member_id = input("Enter member ID: ")

        book = self.find_book(book_id)
        member = self.find_member(member_id)

        if book is None:
            print("Book not found.")
            return

        if member is None:
            print("Member not found.")
            return

        if book.issued:
            print("Book is already issued.")
            return

        book.issued = True
        book.issued_to = member_id

        self.save_data()

        print("Book issued successfully!")

    # ---------------- RETURN BOOK ----------------

    def return_book(self):

        book_id = input("Enter book ID: ")

        book = self.find_book(book_id)

        if book is None:
            print("Book not found.")
            return

        if not book.issued:
            print("This book is not issued.")
            return

        book.issued = False
        book.issued_to = None

        self.save_data()

        print("Book returned successfully!")

    # ---------------- FIND BOOK ----------------

    def find_book(self, book_id):

        for book in self.books:

            if book.book_id == book_id:
                return book

        return None

    # ---------------- FIND MEMBER ----------------

    def find_member(self, member_id):

        for member in self.members:

            if member.member_id == member_id:
                return member

        return None

    # ---------------- SAVE DATA ----------------

    def save_data(self):

        data = {
            "books": [],
            "members": []
        }

        for book in self.books:

            data["books"].append({
                "book_id": book.book_id,
                "title": book.title,
                "author": book.author,
                "issued": book.issued,
                "issued_to": book.issued_to
            })

        for member in self.members:

            data["members"].append({
                "member_id": member.member_id,
                "name": member.name
            })

        try:

            with open("library.json", "w") as file:
                json.dump(data, file, indent=4)

        except IOError:
            print("Error while saving data.")

    # ---------------- LOAD DATA ----------------

    def load_data(self):

        try:

            with open("library.json", "r") as file:
                data = json.load(file)

            for item in data.get("books", []):

                book = Book(
                    item["book_id"],
                    item["title"],
                    item["author"]
                )

                book.issued = item["issued"]
                book.issued_to = item["issued_to"]

                self.books.append(book)

            for item in data.get("members", []):

                member = Member(
                    item["member_id"],
                    item["name"]
                )

                self.members.append(member)

        except FileNotFoundError:

            self.books = []
            self.members = []

        except json.JSONDecodeError:

            print("library.json is corrupted.")

            self.books = []
            self.members = []