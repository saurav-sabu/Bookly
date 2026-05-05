from fastapi import APIRouter, Depends, HTTPException, status
from src.auth.schemas import UserCreate, UserResponse, UserLoginModel
from src.auth.service import UserService
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession
from src.auth.utils import create_access_token,decode_token,verify_password 
from datetime import timedelta
from fastapi.responses import JSONResponse

auth_router = APIRouter()
user_service = UserService()

REFRESH_TOKEN_EXPIRY = 2 

@auth_router.post("/signup",status_code=status.HTTP_201_CREATED,response_model=UserResponse)
async def create_user_account(user_data: UserCreate,session: AsyncSession = Depends(get_session)):
    email = user_data.email
    user_exists = await user_service.user_exist(email,session)
    
    if user_exists:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="User with email already exists")
    else:
        new_user = await user_service.create_user(user_data,session)
        return new_user
    

@auth_router.post("/login")
async def login_users(login_data: UserLoginModel,session: AsyncSession = Depends(get_session)):
    email = login_data.email
    password = login_data.password

    user = await user_service.get_user_by_email(email,session)

    if user:
        password_valid = verify_password(password,user.password_hash)

        if password:
            access_token = create_access_token(
                user_data = {"email":user.email,"user_uid":str(user.uid)}
            )

            refresh_token = create_access_token(
                user_data = {"email":user.email,"user_uid":str(user.uid)},
                refresh=True,
                expiry= timedelta(days=REFRESH_TOKEN_EXPIRY)
            )

            return JSONResponse(
                content={
                    "message":"Login Successfull",
                    "access_token":access_token,
                    "refresh_token":refresh_token,
                    "user":{
                        "email":user.email,
                        "uid":str(user.uid)
                    }
                }
            )
        
    
    raise HTTPException(
        status_code = status.HTTP_403_FORBIDDEN,
        detail="Invalid Email or Password"
    )
