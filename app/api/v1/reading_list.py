from fastapi import APIRouter, Depends
from app.models.schemas import Book
from app.services import book_service


router = APIRouter()

@router.post("/reading-list")
def add_book(book: Book = Depends(Book.as_form)):
    book_id = book_service.add_book_to_reading_list(book)
    return {"message": "Book added", "id": book_id}

@router.get("/reading-list")
def get_books():
    return {"reading_list": book_service.fetch_reading_list()}

@router.get("/reading-list/{title}")
def search_books(title: str):
    return {"Search Results": book_service.search_books_in_reading_list(title)}