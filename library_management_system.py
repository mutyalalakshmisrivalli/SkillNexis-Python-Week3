class Library:
    def __init__(self):
        self.books = ["Python Basics", "Data Science", "Artificial Intelligence"]
        self.issued_books = []

    def display_books(self):
        print("\nAvailable books:")
        available = [book for book in self.books if book not in self.issued_books]
        if available:
            for book in available:
                print("-", book)
        else:
            print("No books are currently available.")

    def add_book(self, title):
        title = title.strip()
        if title and title not in self.books:
            self.books.append(title)
            print("Book added successfully.")
        else:
            print("Enter a valid, new book title.")

    def remove_book(self, title):
        if title in self.books and title not in self.issued_books:
            self.books.remove(title)
            print("Book removed successfully.")
        elif title in self.issued_books:
            print("Return the book before removing it.")
        else:
            print("Book not found.")

    def issue_book(self, title):
        if title in self.books and title not in self.issued_books:
            self.issued_books.append(title)
            print("Book issued successfully.")
        else:
            print("Book is unavailable or does not exist.")

    def return_book(self, title):
        if title in self.issued_books:
            self.issued_books.remove(title)
            print("Book returned successfully.")
        else:
            print("This book was not issued.")


def main():
    library = Library()
    while True:
        print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
        print("1. Display books\n2. Add book\n3. Remove book")
        print("4. Issue book\n5. Return book\n6. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            library.display_books()
        elif choice == "2":
            library.add_book(input("Enter book title: "))
        elif choice == "3":
            library.remove_book(input("Enter book title: ").strip())
        elif choice == "4":
            library.issue_book(input("Enter book title: ").strip())
        elif choice == "5":
            library.return_book(input("Enter book title: ").strip())
        elif choice == "6":
            print("Exiting Library Management System.")
            break
        else:
            print("Invalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()
