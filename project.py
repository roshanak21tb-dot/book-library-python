import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("books.json")


def add_book(books, title, author):
    """Add a book to the library."""
    title = title.strip()
    author = author.strip()

    if not title or not author:
        return False

    books.append({
        "title": title,
        "author": author,
        "read": False
    })
    return True


def search_books(books, keyword):
    """Search books by title or author."""
    keyword = keyword.strip().lower()

    if not keyword:
        return []

    return [
        book for book in books
        if keyword in book["title"].lower()
        or keyword in book["author"].lower()
    ]


def update_status(books, title, read_status):
    """Update a book's reading status."""
    for book in books:
        if book["title"].lower() == title.strip().lower():
            book["read"] = read_status
            return True

    return False


def display_books(books):
    """Display all books."""
    if not books:
        print("Your library is empty.")
        return

    for number, book in enumerate(books, start=1):
        status = "Read" if book["read"] else "Not read"
        print(
            f"{number}. {book['title']} by {book['author']} "
            f"- {status}"
        )


def load_books():
    """Load books from the JSON file."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open(encoding="utf-8") as file:
            books = json.load(file)

        if not isinstance(books, list):
            return []

        for book in books:
            if (
                not isinstance(book, dict)
                or not all(
                    key in book for key in ("title", "author", "read")
                )
                or not isinstance(book["title"], str)
                or not isinstance(book["author"], str)
                or not isinstance(book["read"], bool)
            ):
                return []

        return books

    except (json.JSONDecodeError, OSError):
        print("Could not read the saved library.")
        return []


def save_books(books):
    """Save books to the JSON file."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(books, file, ensure_ascii=False, indent=4)
    except OSError:
        print("Could not save the library.")
        return False

    return True


def main():
    books = load_books()

    while True:
        print("\n=== Personal Library ===")
        print("1. Add a book")
        print("2. View all books")
        print("3. Search for a book")
        print("4. Update reading status")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Book title: ")
            author = input("Author: ")

            if add_book(books, title, author):
                if save_books(books):
                    print("Book added successfully.")
                else:
                    books.pop()
            else:
                print("Title and author cannot be empty.")

        elif choice == "2":
            display_books(books)

        elif choice == "3":
            keyword = input("Enter a title or author: ")
            display_books(search_books(books, keyword))

        elif choice == "4":
            title = input("Enter the book title: ")
            answer = input("Have you read it? (yes/no): ")
            answer = answer.strip().lower()

            if answer not in ("yes", "no"):
                print("Please enter yes or no.")
                continue

            old_status = None

            for book in books:
                if book["title"].lower() == title.strip().lower():
                    old_status = book["read"]
                    break

            if update_status(books, title, answer == "yes"):
                if save_books(books):
                    print("Reading status updated.")
                else:
                    update_status(books, title, old_status)
            else:
                print("Book not found.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose from 1 to 5.")


if __name__ == "__main__":
    main()