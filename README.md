# 📚 FastAPI + MongoDB + Google Books API

This project is a small backend application built with **FastAPI**, **MongoDB**, and the **Google Books API**. It lets you:

* Search books from Google Books.
* Save books to your personal reading list with a status (`reading` or `finished`).
* Retrieve your reading list.
* (Extra Challenge 💡) Get book recommendations based on the same author.

---

## 🏗️ Project Overview

### Flow of data

1. **User request** → sent to FastAPI endpoint.
2. **FastAPI service** → handles validation and business logic.
3. **HTTPX client** → fetches book data from the **Google Books API**.
4. **Motor (MongoDB driver)** → stores or retrieves books from your database.
5. **Response** → JSON result returned to the user.

---

## 📂 Project Structure

```
project-root/
├─ .env                      # Environment variables (Mongo URI, API key)
├─ requirements.txt          # Dependencies
├─ README.md                 # This file :)
│
├─ app/
│  ├─ main.py                # FastAPI app instance, startup/shutdown
│  │
│  ├─ db/
│  │  └─ mongodb.py          # MongoDB connection (Motor client)
│  │
│  ├─ clients/
│  │  └─ google_books_client.py  # Handles calls to Google Books API
│  │
│  ├─ models/
│  │  └─ schemas.py          # Pydantic models (request/response)
│  │
│  ├─ repositories/
│  │  └─ book_repository.py  # CRUD functions for reading list
│  │
│  ├─ services/
│  │  └─ book_service.py     # Business logic (orchestration layer)
│  │
│  ├─ api/
│  │  ├─ routes.py           # Combine routers
│  │  └─ v1/
│  │     ├─ books.py         # GET /books/{title}
│        └─ reading_list.py  # POST & GET /reading-list
```

---

## ⚙️ Setup Instructions

### 1. Clone repository & install dependencies

```bash
git clone <your-repo-url>
cd project-root

# create a virtual environment
python -m venv venv
source venv/bin/activate   # (Linux/Mac)
venv\Scripts\activate      # (Windows)

# install dependencies
pip install -r requirements.txt
```

### 2. Create `.env` file

Inside `project-root/.env`:

```ini
MONGODB_URI=mongodb://localhost:27017
DB_NAME=books_db
GOOGLE_BOOKS_API_KEY=your_api_key_here   # optional (Google Books works without key but has limits)
```

### 3. Run MongoDB

* If you have MongoDB installed locally:

  ```bash
  mongod
  ```
* Or use **MongoDB Atlas** (cloud) and replace the URI in `.env`.

### 4. Start the app

```bash
uvicorn app.main:app --reload
```

Visit API docs at:

* Swagger UI → `http://127.0.0.1:8000/docs`
* ReDoc → `http://127.0.0.1:8000/redoc`

---

## 🔗 API Endpoints

### **1. Search books**

`GET /books/{title}`

* Fetches a list of books from Google Books API by title.
* Example:

  ```
  GET /books/HarryPotter
  ```

### **2. Save to reading list**

`POST /reading-list`

* Saves a book to your reading list with a status (`reading` or `finished`).
* Example body:

  ```json
  {
    "title": "Atomic Habits",
    "authors": ["James Clear"],
    "published_date": "2018",
    "user_status": "reading"
  }
  ```

### **3. Get reading list**

`GET /reading-list`

* Returns all books you’ve saved, with optional filters like `status` or pagination.

### **4. Recommendations (extra challenge 💡)**

`GET /reading-list/{id}/recommendations`

* Returns a list of books by the same author as the one saved in your reading list.

---

## 📦 Requirements

Main libraries used:

* **fastapi\[standard]** → web framework
* **uvicorn** → ASGI server
* **motor** → async MongoDB driver
* **httpx** → async HTTP client
* **python-dotenv** → environment variable loader

---

## 🚀 Future Enhancements

* Add authentication (multi-user reading lists).
* Allow updating `user_status` (PATCH).
* Add caching for Google Books API results.
* Add pagination and sorting to `/reading-list`.

---