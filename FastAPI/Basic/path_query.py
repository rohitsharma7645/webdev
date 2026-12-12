from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# (path + query + body) together

users = []

class User(BaseModel):
    name:str
    age:int

@app.post('/users')
def create_user(user:User):
    users.append(user)
    return{
        'message':'user created',
        'data':user
    }

@app.put('/users/{user_id}')
def update_user(user_id:int, user:User, notify:bool=False):
    if user_id < len(users):     # we're considering idx as id
        users[user_id] = user

        return {
            'message': 'user updated successfully',
            'notify':notify,
            'data':user
        }

