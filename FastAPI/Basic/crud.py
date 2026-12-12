from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel):
    id:int
    title:str
    completed:bool

@app.post('/todos')
def create_todo(todo: Todo):
    todos.append(todo)
    return {
        'message': 'Todo created successfully',
        'todo': todo
    }

@app.get('/todos')
def get_todos():
    return {
        'todos': todos
    }

@app.get('/todo/{id}')
def get_todo(id:int):

    for todo in todos:
        if todo.id == id:
            return todo
    return {'err 404':'not found'}

@app.put('/todo/{id}')
def update_todo(id:int, edited_todo:Todo):
    for idx, todo in enumerate(todos):
            
            if todo.id == id:
                todos[idx] = edited_todo

                return {
                    'message':'Updated successfully',
                    'data':edited_todo
                }

    return {'err 404':'not found'}

@app.delete('/todo/{id}')
def delete_todo(id:int):
    for todo in todos:
        if todo.id == id:
            todos.remove(todo)
            return {'message':'data deleted successfully'
                }
    return {'err 404':'not found'}
