class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = False
        self.issued_to = None

    def show_details(self):
        status = "Issued" if self.issued else "Available"

        print("\nBook Details")
        print("ID     :", self.book_id)
        print("Title  :", self.title)
        print("Author :", self.author)
        print("Status :", status)

        if self.issued:
            print("Issued To:", self.issued_to)