from fastapi import FastAPI
app=FastAPI()

books = ["Python Basics", "Data Science 101", "Web Development", "AI Fundamentals", "Java Guide"]
authors = ["John", "Sarah", "Mike", "Anna", "Chris"]
available = [True, True, False, True, True]

#GET - Display all books with its author and availability status

@app.get("/books")
def display_books():
    result=[]
    for i in range(len(books)):
        if available[i]==True:
            result.append({
                "book": books[i],
                "Author": authors[i],
                "Status": "Available"
            })
        else:
            result.append({
                "book": books[i],
                "Author": authors[i],
                "Status": "Borrowed"
            })
    return result

#GET - Search for a specific book

@app.get("/books/{book_name}")
def search_book(book_name):
    if book_name in books:
        i=books.index(book_name)
        status = "Available" if available[i] else "Borrowed"
        return {
            "book":books[i],
            "author":authors[i],
            "status":status
        }
    return {'Message': 'Book not found!'}

#PUT - Borrow a book

@app.put("/books/{book_name}/borrow")
def borrow_book(book_name):
    if book_name in books:
        i=books.index(book_name)
        if available[i]:
            available[i]=False
            return{"Message": f"You have borrowed {book_name}"}
        else:
            return{'message':"Already borrowed!"}
    return{'message': "Book not found!"}

#PUT - Return a book

@app.put("/books/{book_name}/return")
def return_book(book_name):
    if book_name in books:
        i=books.index(book_name)
        if not available[i]:
            available[i]=True
            return {'message':f'{book_name} has been returned.'}
        else:
            return{'message':"This book wasn't borrowed"}
    return{'message':"Book not found!"}
