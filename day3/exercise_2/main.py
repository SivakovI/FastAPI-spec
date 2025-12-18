from http import HTTPStatus

import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class Book(BaseModel):
    title: str
    author: str | None = None


books_db = {
    1: {"title": "1984", "author": "George Orwell"},
    2: {"title": "To Kill a Mockingbird", "author": "Harper Lee"},
}

app = FastAPI()


@app.post("/books/", status_code=HTTPStatus.CREATED)
def create_book(book: Book):
    book_id = max(books_db.keys()) + 1 if books_db else 1
    books_db[book_id] = book
    return book


@app.get("/books/{book_id}", status_code=HTTPStatus.OK)
def get_book(book_id: int):
    book = books_db.get(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@app.get("/books/", status_code=HTTPStatus.OK)
def get_all_books():
    return books_db


@app.put("/books/{book_id}", status_code=HTTPStatus.OK)
def update_book(book_id: int, book: Book):
    if book_id not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    books_db[book_id] = book
    return books_db[book_id]


@app.delete("/books/{book_id}", status_code=HTTPStatus.OK)
def delete_book(book_id: int):
    if book_id not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    del books_db[book_id]
    return {"detail": "Book deleted successfully"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
