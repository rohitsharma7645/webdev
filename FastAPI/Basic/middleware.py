from fastapi import FastAPI, Request
import time

app = FastAPI()

# @app.middleware('http')
# async def my_middleware(req:Request, call_next):
#     print('Request received')

#     res = await call_next(req)

#     print('Response send')

#     return res


@app.middleware('http')
async def log_middleware(req:Request, next):
    start_time = time.time()

    res = await next(req)

    end_time = time.time()

    process_time = end_time-start_time
    print(f'Path:{req.url.path}, time:{process_time}')

    return res