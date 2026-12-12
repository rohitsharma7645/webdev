import sqlite3
from fastapi import FastAPI, Request

app = FastAPI()

conn =  sqlite3.connect('test.db',check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
create table if not exists todo(
    id int primary key,
    title text,
    completed boolean
)
""")

conn.commit()


@app.get('/')
def home():
    return {
        'msg':'sqlite database connected'
    }