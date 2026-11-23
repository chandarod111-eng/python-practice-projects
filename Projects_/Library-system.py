#  || Library Management System ||


books = [
    {"IDs": 1, "title": "the art of seduction", "author": "robert greene", "quantity": 4, "borrowed": 0}
]


def add_book(books):
    while True:
        try:
            id_input = int(input("Enter book ID: ").strip())
            if id_input <= 0:
                print("ID must be a positive number!")
                continue
            if any(book["IDs"] == id_input for book in books):
                print("ID already exists! Try again.")
                continue
            break
        except ValueError:
            print("Not valid! Please enter a number.")

    while True:
        title_input = input("Enter book title: ").strip().lower()
        if title_input:
            break
        print("Title cannot be empty!")

    while True:
        author_input = input("Enter author name: ").strip().lower()
        if author_input:
            break
        print("Author cannot be empty!")

    while True:
        try:
            quantity_input = int(input("Enter book quantity: ").strip())
            if quantity_input <= 0:
                print("Quantity must be a positive number!")
                continue
            break
        except ValueError:
            print("Not valid! Please enter a number.")

    new_book = {
        "IDs": id_input,
        "title": title_input,
        "author": author_input,
        "quantity": quantity_input,
        "borrowed": 0
    }
    books.append(new_book)
    print(f"'{title_input}' added successfully!\n")


def display_book(books):
    if not books:
        print("Books list is empty!\n")
        return

    print("\n--- Books in Library ---")
    for book in books:
        borrowed_count = book.get("borrowed", 0)
        print(
            f"Id: {book['IDs']} | Title: {book['title']} | "
            f"Author: {book['author']} | Available: {book['quantity']} | Borrowed: {borrowed_count}"
        )
    print()


def search_book(books):
    while True:
        try:
            book_search_input = int(input("Enter book ID to search: ").strip())
            if book_search_input <= 0:
                print("Book ID must be a positive number!")
                continue
            break
        except ValueError:
            print("Not valid! Enter a number.")

    for book in books:
        if book_search_input == book["IDs"]:
            print(f"\nFound -> Id: {book['IDs']} | Title: {book['title']} | Author: {book['author']} | Available: {book['quantity']}\n")
            return

    print(f"Book with ID {book_search_input} does not exist.\n")


def borrow_book(books):
    if not books:
        print("No books available in the library.\n")
        return

    print("\n--- Available Books ---")
    for book in books:
        print(f"Id: {book['IDs']} | Title: {book['title']} | Available: {book['quantity']}")

    while True:
        try:
            borrow_book_no = int(input("Enter the ID of the book you want to borrow: ").strip())
            if borrow_book_no <= 0:
                print("Enter a positive book ID.")
                continue
            break
        except ValueError:
            print("Not valid! Enter a number only.")

    for book in books:
        if book["IDs"] == borrow_book_no:
            if book["quantity"] <= 0:
                print("No copies are available to borrow!\n")
                return
            book["quantity"] -= 1
            book["borrowed"] = book.get("borrowed", 0) + 1
            print(f"'{book['title']}' borrowed successfully!\n")
            return

    print(f"ID {borrow_book_no} does not exist.\n")


def return_book(books):
    if not books:
        print("No books in the library.\n")
        return

    while True:
        try:
            return_book_no = int(input("Enter the ID of the book you want to return: ").strip())
            if return_book_no <= 0:
                print("Enter a positive book ID.")
                continue
            break
        except ValueError:
            print("Not valid! Enter a number only.")

    for book in books:
        if book["IDs"] == return_book_no:
            borrowed_count = book.get("borrowed", 0)
            if borrowed_count <= 0:
                print(f"No borrowed copies of '{book['title']}' to return.\n")
                return
            book["quantity"] += 1
            book["borrowed"] = borrowed_count - 1
            print(f"'{book['title']}' returned successfully! Available copies: {book['quantity']}\n")
            return

    print(f"ID {return_book_no} does not exist.\n")


def total_book(books):
    available_titles = 0
    for book in books:
        if book["quantity"] > 0:
            available_titles += 1
    print(f"Total book titles with available copies: {available_titles}\n")
    return available_titles


def calculate_book(books):
    total_available_copies = 0
    for book in books:
        total_available_copies += book["quantity"]
    print(f"Total available copies: {total_available_copies}\n")
    return total_available_copies


def report_book(books):
    total_available = 0
    total_borrowed = 0

    for book in books:
        total_available += book["quantity"]
        total_borrowed += book.get("borrowed", 0)

    total_copies = total_available + total_borrowed

    print("\n---- Library Copies Report ----")
    print(f"Total Book Titles   : {len(books)}")
    print(f"Available Copies    : {total_available}")
    print(f"Borrowed Copies     : {total_borrowed}")
    print(f"Total Library Copies: {total_copies}")
    print("----------------------------------\n")


def exit_system(books):
    print("\nExiting Library Management System...")
    report_book(books)
    print("Goodbye!")


while True:
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book by ID")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Total Available Book Titles")
    print("7. Calculate Total Available Copies")
    print("8. View Borrowed & Available Report")
    print("9. Exit")

    choice = input("Choose an option (1-9): ").strip()

    if choice == "1":
        add_book(books)
    elif choice == "2":
        display_book(books)
    elif choice == "3":
        search_book(books)
    elif choice == "4":
        borrow_book(books)
    elif choice == "5":
        return_book(books)
    elif choice == "6":
        total_book(books)
    elif choice == "7":
        calculate_book(books)
    elif choice == "8":
        report_book(books)
    elif choice == "9":
        exit_system(books)
        break
    else:
        print("Invalid choice! Please enter a number from 1 to 9.\n")