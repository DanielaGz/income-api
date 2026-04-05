from typing import Optional, List, Dict, Any
from bson import ObjectId
from app.core.repositories.base import BaseRepository
from app.core.database import Database

class CategoryRepository(BaseRepository):
    
    def __init__(self):
        self.collection_name = "categories"
    
    def _get_collection(self):
        db = Database.get_database()
        return db[self.collection_name]
    
    async def create(self, entity: Dict[str, Any]) -> Dict[str, Any]:
        collection = self._get_collection()
        result = await collection.insert_one(entity)
        entity["_id"] = str(result.inserted_id)
        return entity
    
    async def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        collection = self._get_collection()
        category = await collection.find_one({"_id": ObjectId(id)})
        if category:
            category["_id"] = str(category["_id"])
        return category
    
    async def get_all(self) -> List[Dict[str, Any]]:
        collection = self._get_collection()
        categories = []
        async for category in collection.find():
            category["_id"] = str(category["_id"])
            categories.append(category)
        return categories
    
    async def update(self, id: str, entity: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        collection = self._get_collection()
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
        categories = []
        async for category in collection.find(filters):
            category["_id"] = str(category["_id"])
            categories.append(category)
        return categories
    
    async def find_by_type(self, category_type: str) -> List[Dict[str, Any]]:
        return await self.find({"type": category_type})
    
    async def find_by_group(self, group: str) -> List[Dict[str, Any]]:
        return await self.find({"group": group})
