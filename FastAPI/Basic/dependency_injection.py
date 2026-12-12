from fastapi import FastAPI, Depends, Header, HTTPException 
#Depends() - a FastAPI function used to declare a dependency. 
# Header() - Extracts values from HTTP request headers.

app = FastAPI()


# def common_logic():
#     return {
#         'msg':'common logic executed'
#     }

# @app.get('/home')
# def home(data=Depends(common_logic)):
#     return data

# @app.get('/profile')
# def profile(data=Depends(common_logic)):
#     return data


# Dependency function: Verifies the authentication token
def verify_token(token: str = Header(None)):

    # Check whether the received token matches the expected token
    if token != 'secretToken':
        raise HTTPException(
            status_code=401,       # HTTP 401 means Unauthorized
            detail='unauthorized'
        )

    # Return user information if the token is valid
    return {
        'user': 'Authorized user'
    }


# API endpoint to access protected data
@app.get('/data')
def get_data(user=Depends(verify_token)):

    # The verify_token function executes before this endpoint
    # If authentication succeeds, its returned data is stored in 'user'
    return {
        'msg': 'data accessed',
        'user': user
    }
