import book, library, users
b, l, u = book.Book, library.Library, users.User

l1 = l()

def create_user():
    user_new = u(input("Enter username: "))
    if l1.add_user(user_new):
        return {"ok": True, "message": "User added successfully"}
    else:
        return {"ok": False, "message": "The user could not be added"}

def create_book():
    book_new = b(input("Enter title of book: "), input("Enter autor of book: "), int(input("Enter number of books: ")))

    if l1.add_book(book_new):
        return {"ok": True, "message": "Book added successfully"}
    else:
        return {"ok": False, "message": "The book could not be added"}

def lend_book():
    name = input("Enter username: ")
    book_name = ""

    title = input("Enter booktitle: ")
    book_title = ""

    for i in l1.books:
        if title == i.title:
            book_title = i
            break
    else:
        return {"ok": False, "message": "Book does not exist"}

    for i in l1.users:
        if name == i.name:
            book_name = i
            break
    else:
        return {"ok": False, "message": "User dasddoes not exist"}

    return l1.lend_book(book_name, book_title)


