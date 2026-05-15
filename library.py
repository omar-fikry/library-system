from book import Book
from library_user import LibraryUser

class Library:

    def __init__(self):
        self.library_users = {} # key: value,  user_id(int): LibraryUser(object)
        self.books = {} # key: value,  bookid(int): Book(object)
        self.borrowed_books = {} # key: value,  book_id(int): Book(object)
    

    def add_book(self, title, author, price):
        book = Book(title, author, price)
        self.books[book.book_id] = book
        print(f"Book {book.title} added successfully")
    
    def add_user(self, name, age):
        user = LibraryUser(name, age)
        self.library_users[user.user_id] = user
        print(f"User {user.name} added successfully")

    def borrow_book(self, book_id, user_id):

        if user_id not in self.library_users:
            print("user don't exist")
            return
        
        if book_id not in self.books:
            print("book don't exist")
            return

        if book_id in self.borrowed_books:
            print("book already borrowed")
            return

        user = self.library_users[user_id]

        if not user.check_max_borrowed_books():
            print("user can't borrow more books")
            return
        else:
            book = self.books[book_id]
            self.borrowed_books[book_id] = book
            user.add_borrowed_book(book.title)
            book.borrow_book(user.name)
            print(f"book {book.title} borrowed successfully to {user.name}")
#-------------------------------------------------------------------------------------------------------

    def return_book(self, book_id, user_id):
        if user_id not in self.library_users:
            print("user doesn't exist")
            return

        if book_id not in self.books:
            print("book doesn't exist")
            return

        if book_id not in self.borrowed_books:
            print("book is not currently borrowed")
            return

        user = self.library_users[user_id]
        book2 = self.books[book_id]

        if book2.title not in user.borrowed_books:
            print(f"{user.name} did not borrow this book")
            return

        self.borrowed_books.pop(book_id)
        user.remove_borrowed_book(book2.title)
        book2.return_book()

        print(f"book {book2.title} returned successfully by {user.name}")
#-------------------------------------------------------------------------------------------------------

    def list_all_books(self):
        all_books = []
        for book in self.books.values():
            book_dict = {
                "id": book.book_id,
                "title": book.title,
                "author": book.author,
                "price": book.price
            }
            all_books.append(book_dict)
        return all_books

    def list_all_users(self):
        return [user.name for user in self.library_users.values()]
        