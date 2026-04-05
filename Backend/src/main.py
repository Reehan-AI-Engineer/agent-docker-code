from fastapi import FastAPI
import os 
from db.database import *
from contextlib import asynccontextmanager




key = os.environ.get('key')

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)

@app.get("/")
async def root():
    return {"message": "reehan roshan", "key": key}