from fastapi import FastAPI
import os 


app = FastAPI()

key = os.environ.get('key')


@app.get("/")
async def root():
    return {"message": "reehan roshan", "key": key}