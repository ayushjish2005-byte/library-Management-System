from utils import books, issued_books

def return_book():
    book_name= input("Enter the book name :").upper()
    if book_name in issued_books:
        issued_books.remove(book_name)
        books.append(book_name)
        print(f'Book "{book_name}" returned successfully!')
    else:
        print(f'Book "{book_name}" Book not available.')
        