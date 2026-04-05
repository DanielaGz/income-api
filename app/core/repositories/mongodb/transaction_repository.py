from typing import Optional, List, Dict, Any
from bson import ObjectId
from datetime import datetime
from app.core.repositories.base import BaseRepository
from app.core.database import Database

class TransactionRepository(BaseRepository):
    
    def __init__(self):
        self.collection_name = "transactions"
    
    def _get_collection(self):
        db = Database.get_database()
        return db[self.collection_name]
    
    async def create(self, entity: Dict[str, Any]) -> Dict[str, Any]:
        collection = self._get_collection()
        entity["created_at"] = datetime.utcnow()
        result = await collection.insert_one(entity)
        entity["_id"] = str(result.inserted_id)
        return entity
    
    async def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        collection = self._get_collection()
        transaction = await collection.find_one({"_id": ObjectId(id)})
        if transaction:
            transaction["_id"] = str(transaction["_id"])
        return transaction
    
    async def get_all(self) -> List[Dict[str, Any]]:
        collection = self._get_collection()
        transactions = []
        async for transaction in collection.find():
            transaction["_id"] = str(transaction["_id"])
            transactions.append(transaction)
        return transactions
    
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
        transactions = []
        async for transaction in collection.find(filters):
            transaction["_id"] = str(transaction["_id"])
            transactions.append(transaction)
        return transactions
    
    async def find_by_user_id(self, user_id: str) -> List[Dict[str, Any]]:
        return await self.find({"user_id": user_id})
    
    async def find_by_type(self, transaction_type: str) -> List[Dict[str, Any]]:
        return await self.find({"type": transaction_type})
