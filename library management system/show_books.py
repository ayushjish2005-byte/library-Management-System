from utils import books 
def show_book():
    if len(books)==0:
        print("Books not available.")
    else:
        for _ in books :
            print( _ ) 