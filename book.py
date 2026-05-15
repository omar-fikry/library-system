class Book():
    id = 1

    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
        self.is_borrowed = False
        self.borrower = None
        self.book_id = Book.id
        Book.book_id_plus()
    
    @classmethod
    def book_id_plus(cls):
        Book.id += 1

    def __str__(self):
        return f"Book ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Price: {self.price}"

    def borrow_book(self, user):
        self.is_borrowed = True
        self.borrower = user
 