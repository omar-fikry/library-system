from library import Library


def show_menu():
    print("\n--------------------------")
    print("Library Management System")
    print("--------------------------")
    print("1. Add Book")
    print("2. Add User")
    print("3. Borrow Book")
    print("4. List All Books")
    print("5. List All Users")
    print("6. Return Book")
    print("7. Exit")
    print("--------------------------")

def main():

    library = Library()

    while True:
        show_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            price = float(input("Enter book price: "))
            library.add_book(title, author, price)
        elif choice == "2":
            name = input("Enter user name: ")
            age = int(input("Enter your age: "))
            library.add_user(name=name, age=age)
        elif choice == "3":
            book_id = int(input("Enter book id: "))
            user_id = int(input("Enter user id: "))
            library.borrow_book(book_id, user_id)
        elif choice == "4":
            books = library.list_all_books()
            print(books)
        elif choice == "5":
            users = library.list_all_users()
            print(users)
        elif choice == "6":
            book_id = int(input("Enter book id: "))
            user_id = int(input("Enter user id: "))
            library.return_book(book_id, user_id)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()