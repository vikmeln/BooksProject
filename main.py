from typing import Annotated
from fastapi import FastAPI, status, HTTPException, Query, Response, Cookie
from Book import Book
app = FastAPI()
books = [
    {
        "id": 1,
        "title": "Harry Potter",
        "author": "J. K. Rowling"
    },
    {
        "id": 2,
        "title": "The Little Prince",
        "author": "Antoine de Saint-Exupéry"
    }
]

@app.get("/books", status_code=status.HTTP_200_OK)
async def get_books():
    return books

@app.get("/books/search", status_code=status.HTTP_200_OK)
async def search_books(title: Annotated[str, Query(min_length=1, max_length=50)]):
    sbooks = []
    for book in books:
        if title.lower() in book["title"].lower():
            sbooks.append(book)
    return sbooks

@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def get_book(book_id: int, response: Response, last_book_id: Annotated[int | None, Cookie()] = None):
    current_book = None
    previous_book = None
    for book in books:
        if book["id"] == book_id:
            current_book = book
        if last_book_id is not None and book["id"] == last_book_id:
            previous_book = book
    if current_book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    response.set_cookie(key="last_book_id", value=str(book_id))
    return {"previous_book": previous_book, "current_book": current_book}

@app.post("/books", status_code=status.HTTP_201_CREATED)
async def create_book(book: Book):
    newbook = {
        "id": len(books) + 1,
        "title": book.title,
        "author": book.author
    }
    books.append(newbook)
    return newbook

@app.put("/books/{book_id}", status_code=status.HTTP_200_OK)
async def update_book(book_id: int, updatebook: Book):
    for book in books:
        if book["id"] == book_id:
            book["title"] = updatebook.title
            book["author"] = updatebook.author
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

@app.delete("/books/{book_id}", status_code=status.HTTP_200_OK)
async def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
