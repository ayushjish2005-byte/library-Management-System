from utils import books, issued_books

def issue_book():
    book_name= input("Enter the book name :").upper()
    if book_name in books:
        issued_books.append(book_name)
        books.remove(book_name)
        print(f'Book "{book_name}" issued successfully!')
    else:
        print(f'Book "{book_name}" is not available.')
        