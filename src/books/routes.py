from fastapi import APIRouter, status, HTTPException, Depends
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import List
from src.books.schemas import Books, BooksUpdate, BookCreate
from src.db.main import get_session
from src.books.service import BookService

book_router = APIRouter()
book_service = BookService()


@book_router.get("/",response_model=List[Books])
async def get_all_books(session:AsyncSession = Depends(get_session)):
    books = await book_service.get_all_books(session)
    return books

@book_router.post("/",status_code=status.HTTP_201_CREATED,response_model=Books)
async def create_book(data:BookCreate,session:AsyncSession = Depends(get_session)):
    new_book = await book_service.create_book(data,session)
    return new_book

@book_router.get("/{book_id}")
async def get_book(book_uid:str,session:AsyncSession = Depends(get_session)):
    book = await book_service.get_book(book_uid,session)
    if book:
        return book
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book Not Found")

@book_router.patch("/{book_id}")
async def update_books(book_uid:str,data:BooksUpdate,session:AsyncSession = Depends(get_session)):
    update_book = await book_service.update_book(book_uid,data,session)
    if update_book:
        return update_book
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book Not Found")


@book_router.delete("/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_books(book_uid:str,session:AsyncSession = Depends(get_session)):
    delete_book = await book_service.delete_book(book_uid,session)
    if delete_book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book Not Found")
    else:
        return {}
        