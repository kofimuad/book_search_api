from app.db.mongodb import books_db

collection = books_db["reading_list"]

def add_book(book_data: dict):
    result = collection.insert_one(book_data)
    return str(result.inserted_id)

def get_all_books():
    return list(collection.find({}, {"_id": 0}))

def get_books_by_title(title: str):
    return list(
        collection.find(
            {"title": {"$regex": title, "$options": "i"}},
            {"_id": 0}
        )
    )