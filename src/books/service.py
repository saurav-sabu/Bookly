from sqlmodel.ext.asyncio.session import AsyncSession
from src.books.schemas import BookCreate, Books, BooksUpdate
from sqlmodel import select,desc
from src.books.models import Books
from datetime import datetime, date

class BookService:

    async def get_all_books(self,session: AsyncSession):
        statement = select(Books).order_by(desc(Books.created_at))
        result = await session.exec(statement)
        return result.all()

    async def get_book(self,book_uid:str,session: AsyncSession):
        statement = select(Books).where(Books.uid==book_uid)
        result = await session.exec(statement)
        book = result.first()
        return book if book is not None else None
 
    async def create_book(self,book_data:BookCreate,session: AsyncSession):
        book_data = book_data.model_dump()
        new_book = Books(**book_data)
        session.add(new_book)
        await session.commit()
        return new_book


    async def update_book(self,book_uid:str,update_book:BooksUpdate,session: AsyncSession):
        book_to_update = await self.get_book(book_uid,session)

        if book_to_update:
            update_book_data = update_book.model_dump()
            for k,v in update_book_data.items():
                setattr(book_to_update,k,v)
            await session.commit()
            return update_book_data
        else:
            return None

    async def delete_book(self,book_uid:str,session: AsyncSession):
        book_to_delete = await self.get_book(book_uid,session)

        if book_to_delete:
            await session.delete(book_to_delete)
            await session.commit()
            return {}
        else:
            return None
