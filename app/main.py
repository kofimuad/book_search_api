from fastapi import FastAPI
from app.api.routes import api_router

app = FastAPI(title="Book Search API")

@app.get("/")
def root():
    return {"message": "Google Books API Project is running!"}

app.include_router(api_router)