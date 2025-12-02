from book import Book

class Library:
	def __init__(self):
		self.books = []
		self.users = []
		self.borrowed_books = {}

	def add_book(self, book):
		self.books.append(book)
		return True

	def lend_book(self, book, user):
		if user not in self.users: 
			return {"ok": False, "message": "The user does not exist"}

		if book.lend_book():
			if user.name in self.borrowed_books:
				self.borrowed_books[user.name].append(book)
			else:
				self.borrowed_books[user.name] = [book]

			return {"ok": True, "message": "Book successfully loaned"}

		return {"ok": False, "message": "All copies have been loaned"}

	def return_book(self, book, user):
		if user not in self.users: 
			return {"ok": False, "message": "The user does not exist"}

		if book.return_book():
			if len(self.borrowed_books[user.name]) == 1:
				del(self.borrowed_books[user.name])
			else:
				self.borrowed_books[user.name].remove(book)

			return {"ok": True, "message": "Book successfully returned"}

		return {"ok": False, "message": "All copies have been returned"}