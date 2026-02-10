from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional
from app.core.config import settings

# Global database client
mongodb_client: Optional[AsyncIOMotorClient] = None


async def connect_to_mongo():
    global mongodb_client
    mongodb_client = AsyncIOMotorClient(settings.DATABASE_URL)
    print("✅ Connected to MongoDB")


async def close_mongo_connection():
    global mongodb_client
    if mongodb_client:
        mongodb_client.close()
        print("❌ Closed MongoDB connection")


def get_database():
    if mongodb_client is None:
        raise Exception("Database not connected")
    return mongodb_client.proctoring


# Collection helpers
def get_collection(collection_name: str):
    db = get_database()
    return db[collection_name]
