class LibraryUser():
    id = 1

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.borrowed_books = []
        self.max_borrowed_books = 3
        self.user_id = LibraryUser.id
        LibraryUser.id += 1

    def check_max_borrowed_books(self):
        if len(self.borrowed_books) >= self.max_borrowed_books:
            return False
        else:
            return True

    def add_borrowed_book(self, book):
        self.borrowed_books.append(book)

    def remove_borrowed_book(self, book):
        if book in self.borrowed_books:
           self.borrowed_books.remove(book)
    