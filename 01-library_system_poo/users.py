class User:
    def __init__(self, name):
        self.name = name
        self.books = []

    def lend_book(self, book):
        self.books.append(book)

    def return_book(self, book):
        self.books.remove(book)
