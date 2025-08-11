import json
import os

DATA_FILE = "library_data.json"

class Member:
    def __init__(self, name, borrowed_books=None):
        self.name = name
        self.__borrowed_books = borrowed_books if borrowed_books else []

    def borrow_book(self, book_title):
        self.__borrowed_books.append(book_title)

    def return_book(self, book_title):
        if book_title in self.__borrowed_books:
            self.__borrowed_books.remove(book_title)

    def get_borrowed_books(self):
        return self.__borrowed_books[:]

    def to_dict(self):
        return {"name": self.name, "borrowed_books": self.__borrowed_books}


class Library:
    def __init__(self, name):
        self.name = name
        self.__books = []
        self.__members = []
        self.load_data()

    def add_book(self, book_title):
        if book_title not in self.__books:
            self.__books.append(book_title)
            print(f'"{book_title}" added to {self.name}.')
            self.save_data()
        else:
            print(f'"{book_title}" already exists.')

    def remove_book(self, book_title):
        if book_title in self.__books:
            self.__books.remove(book_title)
            print(f'"{book_title}" removed from {self.name}.')
            self.save_data()
        else:
            print(f'"{book_title}" not found.')

    def register_member(self, member):
        if member.name not in [m.name for m in self.__members]:
            self.__members.append(member)
            print(f'Member "{member.name}" registered.')
            self.save_data()
        else:
            print(f'Member "{member.name}" is already registered.')

    def lend_book(self, member_name, book_title):
        member = self.__find_member(member_name)
        if member:
            if book_title in self.__books:
                self.__books.remove(book_title)
                member.borrow_book(book_title)
                print(f'"{book_title}" lent to {member.name}.')
                self.save_data()
            else:
                print(f'"{book_title}" is not available.')
        else:
            print(f'Member "{member_name}" not found.')

    def accept_return(self, member_name, book_title):
        member = self.__find_member(member_name)
        if member:
            if book_title in member.get_borrowed_books():
                member.return_book(book_title)
                self.__books.append(book_title)
                print(f'"{book_title}" returned by {member.name}.')
                self.save_data()
            else:
                print(f'"{member.name}" did not borrow "{book_title}".')
        else:
            print(f'Member "{member_name}" not found.')

    def list_books(self):
        print(f"\nBooks in {self.name}:")
        if self.__books:
            for book in self.__books:
                print(f"- {book}")
        else:
            print("No books available.")

    def list_members(self):
        print(f"\nMembers of {self.name}:")
        if self.__members:
            for member in self.__members:
                borrowed = member.get_borrowed_books()
                print(f"- {member.name} (Borrowed: {', '.join(borrowed) if borrowed else 'None'})")
        else:
            print("No members registered.")

    def __find_member(self, member_name):
        for member in self.__members:
            if member.name == member_name:
                return member
        return None

    def save_data(self):
        data = {
            "books": self.__books,
            "members": [m.to_dict() for m in self.__members]
        }
        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                data = json.load(file)
                self.__books = data.get("books", [])
                self.__members = [Member(m["name"], m.get("borrowed_books", [])) for m in data.get("members", [])]


# Interactive Menu
def run_library_system():
    library = Library("Central Library")

    while True:
        print("\n=== Library Management System ===")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Register Member")
        print("4. Lend Book")
        print("5. Return Book")
        print("6. List Books")
        print("7. List Members")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter book title: ")
            library.add_book(title)
        elif choice == "2":
            title = input("Enter book title to remove: ")
            library.remove_book(title)
        elif choice == "3":
            name = input("Enter member name: ")
            library.register_member(Member(name))
        elif choice == "4":
            name = input("Enter member name: ")
            title = input("Enter book title to lend: ")
            library.lend_book(name, title)
        elif choice == "5":
            name = input("Enter member name: ")
            title = input("Enter book title to return: ")
            library.accept_return(name, title)
        elif choice == "6":
            library.list_books()
        elif choice == "7":
            library.list_members()
        elif choice == "8":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    run_library_system()
