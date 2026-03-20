""" This is a menu driven console application that allows the users to manage a book library.
Users can add/search/list/delete/editbook details.
A book details consist of book id, title, author, price.
Each book is represented by a tuple containing the book details in the above sequence.
A library is a list of books

For example:

[

(12, 'Let us C', 'Y Kanitkar', 499),
(38, 'Life is Good', 'Robert', 999),

]
"""

import os
from secrets import choice

# global variable, a list of books
books = [
(123, 'Python Unleashed', 'John Doe', 1399),
(312, 'Let us C', 'Y Kanitkar', 399),
(381, 'Life is Good', 'Robert', 2999),
]

def list_all_books():
    global books
    if len(books) == 0:
        print('No books in the library. Please add few books')
        return
    
    print('-'*65)
        
    print(f'{"ID":5}{"TITLE":25}{"AUTHOR":25}{"PRICE":10}')

    print('-'*65)
    for book_id, title, author, price in books:
    
        print(f'{book_id:<5}{title:25}{author:25}{price:<10.2f}')

    print('-'*65)


def delete_book():
    try:
        book_id = int(input('Enter the book id to delete: '))
    except:
        print('Invalid book id. please try again')
        return
    
    found = False
    for index, book in enumerate(books):
        if book[0] == book_id:
            book_to_delete = book[index]
            print(f"Book found for id{book_id}")
            print(f'Title: {book_to_delete[1]}')
            print(f'Author: {book_to_delete[2]}')
            print(f'Price: {book_to_delete[3]}')
            CHOICE = input('Are you sure you want to delete this book? (Y/N): ')

            if choice.lower() == 'y':
                books.pop(index)
                print("Book deleted successfully")
            else:
                print('Book was not deleted')
            found = True
            break

    if not found:
        print('book id not found. Please try again')    



def menu() -> int:
    os.system('cls')
    print("=== Library Management APP ===")
    print("===       MAIN MENU       ===")
    print("""
0.Exit
1.Add a new book details
2.List all books
3.Edit a book
4.Delete a book
5.Save as CSV file
6.Save as JSON file

""")
  
    choice = input("Enter your choice: ")
    try:
        choice = int(choice)

    except:
        choice = -1

    return choice
   
def main():
    while True:
        ans = menu()
        if ans == 0:
            break
        if ans< 1 or ans > 6:
            print("Invalid choice, try again")
        elif ans == 1:
            ...
        elif ans == 2:
            list_all_books()
        elif ans == 3:
            ...
        elif ans == 4:
            ...
        elif ans == 5:
            ...
        elif ans == 6:
            ...
                
        # do this before continuing the loop
        input("Hit ENTER/RETURN key to continue")

    #last line in the main() function
    print('Thanks for using our App.')


#call the main function
main()
