from fastapi import APIRouter, HTTPException
from bson import ObjectId
from database import book_collection, book_helper
from models import Book, UpdateBook

router = APIRouter()

# CREATE a new book
@router.post("/", response_description="Add new book")
async def add_book(book: Book):
    new_book = await book_collection.insert_one(book.model_dump())
    created_book = await book_collection.find_one({"_id": new_book.inserted_id})
    return book_helper(created_book)

# READ all books
@router.get("/", response_description="List all books")
async def list_books():
    books = []
    async for book in book_collection.find():
        books.append(book_helper(book))
    return books

# READ one book by ID
@router.get("/{id}", response_description="Get a book")
async def get_book(id: str):
    book = await book_collection.find_one({"_id": ObjectId(id)})
    if book:
        return book_helper(book)
    raise HTTPException(status_code=404, detail="Book not found")

# UPDATE a book
@router.put("/{id}", response_description="Update a book")
async def update_book(id: str, data: UpdateBook):
    data = {k: v for k, v in data.model_dump().items() if v is not None}
    if len(data) >= 1:
        update_result = await book_collection.update_one({"_id": ObjectId(id)}, {"$set": data})
        if update_result.modified_count == 1:
            updated_book = await book_collection.find_one({"_id": ObjectId(id)})
            return book_helper(updated_book)
    raise HTTPException(status_code=404, detail="Book not found or no changes made")

# DELETE a book
@router.delete("/{id}", response_description="Delete a book")
async def delete_book(id: str):
    delete_result = await book_collection.delete_one({"_id": ObjectId(id)})
    if delete_result.deleted_count == 1:
        return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=404, detail="Book not found")
