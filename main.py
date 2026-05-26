from fastapi import FastAPI

from database import engine
from models import Base

from routes.auth_routes import router as auth_router
from routes.notes_routes import router as auth_notes

Base.metadata.create_all(bind=engine)

app=FastAPI()

app.include_router(auth_router)
app.include_router(auth_notes)

@app.get("/")
def home():
    return {"message":"api is running"}