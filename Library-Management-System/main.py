from library import Library


def menu():

    library = Library()

    while True:

        print("\n================================")
        print("      LIBRARY MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Book")
        print("2. Show All Books")
        print("3. Search Book")
        print("4. Add Member")
        print("5. Show All Members")
        print("6. Issue Book")
        print("7. Return Book")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            library.add_book()

        elif choice == "2":
            library.show_books()

        elif choice == "3":
            library.search_book()

        elif choice == "4":
            library.add_member()

        elif choice == "5":
            library.show_members()

        elif choice == "6":
            library.issue_book()

        elif choice == "7":
            library.return_book()

        elif choice == "8":
            print("Thank you for using Library Management System.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    menu()