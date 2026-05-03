from fastapi import FastAPI, Header
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

class BookCreate(BaseModel):
    title: str
    author: str


@app.get("/")
async def read_root():
    return {"message":"Hello World"}

# @app.get("/greet/{name}")
# async def greet(name:str):
#     return {"message":f"Hello {name}"}

# @app.get("/greet")
# async def greet(name:str):
#     return {"message":f"Hello {name}"}

# @app.get("/greet/{name}")
# async def greet(name:str,age:int):
#     return {"message":f"Hello my name is {name} and my age is {age}"}

# @app.get("/greet")
# async def greet(age:int,name:Optional[str] = None):
#     return {"message":f"Hello my name is {name} and my age is {age}"}

# @app.post("/create_book")
# async def create_book(data: BookCreate):
#     return {
#         "title":data.title,
#         "author":data.author
#     }

@app.get("/get_headers",status_code=200)
async def get_headers(accept:str = Header(None),contentType: str = Header(None),user_agent: str = Header(None)):
    req_headers = {}
    req_headers["Accept"] = accept
    req_headers["Content-Type"] = contentType
    req_headers["User-Agent"] = user_agent
    return req_headers