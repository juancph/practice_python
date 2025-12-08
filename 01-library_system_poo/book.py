class Book:
	def __init__(self, title, author, number):
		self.title = title
		self.author = author
		self.number = number
		self.initial_number = number

	def lend_book(self):
		if self.number <= 0: return False
		self.number -= 1
		return True

	def return_book(self):
		if self.number == self.initial_number: return False
		self.number += 1
		return True
