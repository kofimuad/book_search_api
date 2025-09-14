import httpx
import os
from app.repositories import book_repository
from app.models.schemas import Book
from app.clients import google_books_client


GOOGLE_BOOKS_API_URL = os.getenv("GOOGLE_BOOKS_API_URL", "https://www.googleapis.com/books/v1/volumes")


async def search_books(title: str):
    url = f"{GOOGLE_BOOKS_API_URL}?q=intitle:{title}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        response.raise_for_status()
        data = response.json()

    results = []
    for item in data.get("items", []):
        volume = item.get("volumeInfo", {})
        results.append({
            "title": volume.get("title"),
            "authors": volume.get("authors", []),
            "published_date": volume.get("publishedDate", "Unknown")
        })
    return results

def add_book_to_reading_list(book: Book):
    return book_repository.add_book(book.model_dump())

def fetch_reading_list():
    return book_repository.get_all_books()

def search_books_in_reading_list(title: str):
    return book_repository.get_books_by_title(title)

async def recommend_books_by_author(author: str):
    data = await google_books_client.search_books_by_author(author)
    items = data.get("items", [])


    recommedations = []

    for item in items:
        volume_info = item.get("volumeInfo", {})
        recommedations.append({
            "title": volume_info.get("title"),
            "authors": volume_info.get("authors", []),
            "date_published": volume_info.get("publishedDate")
        })

    return recommedations

async def recommend_books_by_title(title: str):
    data = await google_books_client.search_books_by_title(title)
    items = data.get("items", [])


    recommedations = []

    for item in items:
        volume_info = item.get("volumeInfo", {})
        recommedations.append({
            "title": volume_info.get("title"),
            "authors": volume_info.get("authors", []),
            "date_published": volume_info.get("publishedDate")
        })

    return recommedations
