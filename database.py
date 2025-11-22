from motor.motor_asyncio import AsyncIOMotorClient

MONGO_DETAILS = "mongodb://localhost:27017"  # Change if using MongoDB Atlas

client = AsyncIOMotorClient(MONGO_DETAILS)
database = client.bookstore_db
book_collection = database.get_collection("books_collection")

# Helper function to convert Mongo document to Python dict
def book_helper(book) -> dict:
    return {
        "id": str(book["_id"]),
        "title": book["title"],
        "author": book["author"],
        "price": book["price"],
        "in_stock": book["in_stock"],
    }
