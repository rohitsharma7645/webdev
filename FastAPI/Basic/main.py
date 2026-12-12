from fastapi import FastAPI

app = FastAPI()

# home
@app.get('/')
def home():
    return {"message": "Hello, World!"}

# about 
@app.get('/about')
def about():
    return {"message": "This is the about page."}

# users
@app.get('/users')
def users():
    return {'users': ['Alice', 'Bob', 'Charlie']}

# user by id
@app.get('/users/{user_id}')
# def get_user(user_id):      # it can accept any type of data
#     return {'user_id':user_id}
def get_user(user_id:int):     # accepts only integer type of data
    return {'user_id':user_id}


# query parameters
@app.get('/user/search')
def search_users(name:str=None):     # str=None is used to make the query parameter optional. means if the user does not provide a name, it will be None and does not throw an error. if we do not provide str=None, it will throw an error if the user does not provide a name.
    return {'name': name}

@app.get('/products')
def get_products(limit:int=10):    # default value of limit is 10.
    return {'limit': limit}

@app.get('/items')
def get_items(name:str=None, price: int=100):
    return {'name': name, 'price': price}


# post request
@app.post('/users')
def create_user(name:str, age:int):
    return {'name': name, 'age': age}

# def create_user(user: dict):  # but here we can't validate the data. so we will use pydantic model to validate the data.
#     return {
#         'message': 'User created successfully',
#         'user': user
#         }