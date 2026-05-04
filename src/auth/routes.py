from fastapi import APIRouter, Depends, HTTPException, status
from src.auth.schemas import UserCreate, UserResponse
from src.auth.service import UserService
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession


auth_router = APIRouter()
user_service = UserService()

@auth_router.post("/signup",status_code=status.HTTP_201_CREATED,response_model=UserResponse)
async def create_user_account(user_data: UserCreate,session: AsyncSession = Depends(get_session)):
    email = user_data.email
    user_exists = await user_service.user_exist(email,session)
    
    if user_exists:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="User with email already exists")
    else:
        new_user = await user_service.create_user(user_data,session)
        return new_user