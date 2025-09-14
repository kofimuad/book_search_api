from fastapi import APIRouter
from app.api.v1 import books, reading_list

api_router = APIRouter()

# include sub-routers
api_router.include_router(books.router, tags=["Books"])
api_router.include_router(reading_list.router, tags=["Reading List"])
