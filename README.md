# Library Book Management System

This is a simple library book management program I made while learning Python lists and FastAPI.

### Python Lists

The first part uses lists to store books, authors and availability. It has options to:

* Display books
* Borrow a book
* Return a book
* Search for a book
* Delete a book

### FastAPI

I also created a simple API version using FastAPI.

The API has:

* `GET /books` - Display all books
* `GET /books/{book_name}` - Search for a book
* `PUT /books/{book_name}/borrow` - Borrow a book
* `PUT /books/{book_name}/return` - Return a book

This was done as part of my Python practice and learning API programming.
