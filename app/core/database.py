from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()

class Database:
    client: Optional[AsyncIOMotorClient] = None
    
    @classmethod
    def get_client(cls) -> AsyncIOMotorClient:
        if cls.client is None:
            raise Exception("Database not initialized")
        return cls.client
    
    @classmethod
    def get_database(cls):
        mongodb_url = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
        database_name = os.getenv("DATABASE_NAME", "income_api")
        return cls.get_client()[database_name]

async def connect_db():
    mongodb_url = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    Database.client = AsyncIOMotorClient(mongodb_url)
    
    # Crear índice único para el campo email en la colección users
    db = Database.get_database()
    await db.users.create_index("email", unique=True)
    
    print(f"✓ Connected to MongoDB")

async def close_db():
    if Database.client:
        Database.client.close()
        print("✓ MongoDB connection closed")
