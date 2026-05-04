from src.auth.models import User
from src.auth.schemas import UserCreate, UserResponse
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from src.auth.utils import generate_password_hash, verify_password

class UserService:

    async def get_user_by_email(self,email:str,session:AsyncSession):
        statement = select(User).where(User.email == email)
        result = await session.exec(statement)
        return result.first()
    
    async def user_exist(self,email:str,session:AsyncSession):
        user = await self.get_user_by_email(email,session)
        if user:
            return True
        else:
            return False
        
    async def create_user(self,user_data:UserCreate,session:AsyncSession):
        user_data = user_data.model_dump()
        new_user = User(**user_data)
        new_user.password_hash = generate_password_hash(user_data["password"])
        session.add(new_user)
        await session.commit()
        return new_user



    
