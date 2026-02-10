"""Create test users for ProctorAI"""
import asyncio
import sys
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient

# Add backend to path
sys.path.insert(0, '.')

from app.core.security import get_password_hash

async def create_test_users():
    # Connect to MongoDB
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    db = client.proctoring
    users = db.users
    
    # Clear existing users (optional)
    print("Clearing existing users...")
    await users.delete_many({})
    
    # Test users
    test_users = [
        {
            "email": "admin@test.com",
            "full_name": "Admin User",
            "role": "admin",
            "hashed_password": get_password_hash("admin123"),
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        },
        {
            "email": "student@test.com",
            "full_name": "Student User",
            "role": "student",
            "hashed_password": get_password_hash("password123"),
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
    ]
    
    # Insert users
    result = await users.insert_many(test_users)
    print(f"✅ Created {len(result.inserted_ids)} test users:")
    print("   - admin@test.com / admin123 (Admin)")
    print("   - student@test.com / password123 (Student)")
    
    # Verify
    count = await users.count_documents({})
    print(f"\nTotal users in database: {count}")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(create_test_users())
