from fastapi import FastAPI
from routes import books

app = FastAPI(title="📚 FastAPI Bookstore with MongoDB")

app.include_router(books.router, prefix="/books", tags=["Books"])

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI Bookstore API!"}
