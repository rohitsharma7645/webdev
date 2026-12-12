from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# class User(BaseModel):
#     name:str
#     age:int
#     email:str

# @app.post('/user')
# def create_user(user: User):  # here we can validate the data using pydantic
#     return {
#         'message': 'User created successfully',
#         'user': user
#         }


# nested pydantic model
class Address(BaseModel):
    city:str
    state:str

class User(BaseModel):
    name:str
    age:int
    email:str
    address: Address