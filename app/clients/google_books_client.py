import httpx

GOOGLE_BOOKS_API = "https://www.googleapis.com/books/v1/volumes"


async def search_books_by_title(title: str):
   query_params = {"q": f"intitle:{title}"}
   async with httpx.AsyncClient() as client:
      response = await client.get(GOOGLE_BOOKS_API, params=query_params)
      response.raise_for_status()
      return response.json()
   
async def search_books_by_author(author: str):
   query_params = {"q": f"intitle:{author}"}
   async with httpx.AsyncClient() as client:
      response = await client.get(GOOGLE_BOOKS_API, params=query_params)
      response.raise_for_status()
      return response.json()