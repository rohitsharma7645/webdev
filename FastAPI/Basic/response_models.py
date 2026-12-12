from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name:str
    age:int
    password:str

class UserResponse(BaseModel):
    name:str
    age:int

@app.get('/user', response_model=UserResponse)    # response_model is a fixed param in fastapi
def get_user():
    return {
        'name':'Bob',
        'age':21,
        'passwors':'1234'
    }