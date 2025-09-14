from fastapi import APIRouter
from app.services.book_service import search_books
from app.services.book_service import recommend_books_by_author, recommend_books_by_title

router = APIRouter()

@router.get("/books/{title}")
async def get_books(title: str):
    return {"results": await search_books(title)}

@router.get("/recommendations/{author}")
async def get_recommendations(author: str):
    data = await recommend_books_by_author(author)
    return {"recommendations": data}

@router.get("/recommendations/{title}")
async def get_recommendations(title: str):
    data = await recommend_books_by_title(title)
    return {"recommendations": data}