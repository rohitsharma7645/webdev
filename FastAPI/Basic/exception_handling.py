
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

app = FastAPI()


# Custom exception class
class UserNotFound(Exception):
    def __init__(self, id: int):
        self.id = id  # Store the user ID



# Global exception handler for UserNotFound
# global exception handler uses request and jsonresponse
@app.exception_handler(UserNotFound)
def user_not_found(request: Request, exc: UserNotFound):

    # Return a custom JSON error response
    return JSONResponse(
        status_code=404,
        content={
            'msg': 'user not found'
        }
    )


@app.get('/user/{id}')
def get_user(id: int):

    # Check whether the user ID exists
    if id != 1:
        raise UserNotFound(id)  # Raise custom exception

    return {
        'id': 1,
        'name': 'Rohit'
    }
