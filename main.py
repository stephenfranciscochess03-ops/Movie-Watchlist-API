from fastapi import FastAPI
from CRUD import router
from movie_db import init_db, get_connection

app = FastAPI()

init_db()
app.include_router(router)