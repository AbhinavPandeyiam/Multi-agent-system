from fastapi import FastAPI
from routes.query import router

app = FastAPI()
app.include_router(router)