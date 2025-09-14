from pydantic import BaseModel
from typing import List
from fastapi import Form


class Book(BaseModel):
    title: str
    authors: List[str]
    published_date: str
    user_status: str

    @classmethod
    def as_form(
        cls,
        title: str = Form(...),
        authors: str = Form(...),
        published_date: str = Form(...),
        user_status: str = Form(...)
    ):
        authors_list = [a.strip() for a in authors.split(",")]
        return cls(
            title=title,
            authors=authors_list,
            published_date=published_date,
            user_status=user_status
        )
