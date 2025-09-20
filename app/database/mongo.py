from motor.motor_asyncio import AsyncIOMotorClient

uri = "mongodb+srv://Rajesh:rajesh143@practice.ttum4.mongodb.net/?retryWrites=true&w=majority&appName=Practice"

client = AsyncIOMotorClient(uri)
db = client["fastapi"]
users_collection = db["users"]
