from typing import Optional, List, Dict, Any
from bson import ObjectId
from datetime import datetime
from app.core.repositories.base import BaseRepository
from app.core.database import Database

class UserRepository(BaseRepository):
    
    def __init__(self):
        self.collection_name = "users"
    
    def _get_collection(self):
        db = Database.get_database()
        return db[self.collection_name]
    
    async def create(self, entity: Dict[str, Any]) -> Dict[str, Any]:
        collection = self._get_collection()
        now = datetime.utcnow()
        entity["created_at"] = now
        entity["updated_at"] = now
        result = await collection.insert_one(entity)
        entity["_id"] = str(result.inserted_id)
        return entity
    
    async def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        collection = self._get_collection()
        user = await collection.find_one({"_id": ObjectId(id)})
        if user:
            user["_id"] = str(user["_id"])
        return user
    
    async def get_all(self) -> List[Dict[str, Any]]:
        collection = self._get_collection()
        users = []
        async for user in collection.find():
            user["_id"] = str(user["_id"])
            users.append(user)
        return users
    
    async def update(self, id: str, entity: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        collection = self._get_collection()
        entity["updated_at"] = datetime.utcnow()
        result = await collection.find_one_and_update(
            {"_id": ObjectId(id)},
            {"$set": entity},
            return_document=True
        )
        if result:
            result["_id"] = str(result["_id"])
        return result
    
    async def delete(self, id: str) -> bool:
        collection = self._get_collection()
        result = await collection.delete_one({"_id": ObjectId(id)})
        return result.deleted_count > 0
    
    async def find(self, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        collection = self._get_collection()
        users = []
        async for user in collection.find(filters):
            user["_id"] = str(user["_id"])
            users.append(user)
        return users
    
    async def get_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        collection = self._get_collection()
        user = await collection.find_one({"email": email})
        if user:
            user["_id"] = str(user["_id"])
        return user
    
    async def email_exists(self, email: str) -> bool:
        user = await self.get_by_email(email)
        return user is not None
