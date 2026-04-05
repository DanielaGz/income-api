from typing import List, Optional
from app.schemas.transaction import TransactionCreate, TransactionUpdate, TransactionResponse
from app.core.repositories.mongodb.transaction_repository import TransactionRepository

class TransactionService:
    
    def __init__(self, repository: TransactionRepository):
        self.repository = repository
    
    async def create_transaction(self, transaction_data: TransactionCreate) -> TransactionResponse:
        transaction_dict = transaction_data.model_dump()
        transaction_dict["type"] = transaction_data.type.value
        created_transaction = await self.repository.create(transaction_dict)
        return TransactionResponse(**created_transaction)
    
    async def get_transaction(self, transaction_id: str) -> Optional[TransactionResponse]:
        transaction = await self.repository.get_by_id(transaction_id)
        if transaction:
            return TransactionResponse(**transaction)
        return None
    
    async def get_all_transactions(
        self, 
        user_id: Optional[str] = None, 
        transaction_type: Optional[str] = None
    ) -> List[TransactionResponse]:
        if user_id:
            transactions = await self.repository.find_by_user_id(user_id)
        elif transaction_type:
            transactions = await self.repository.find_by_type(transaction_type)
        else:
            transactions = await self.repository.get_all()
        
        return [TransactionResponse(**transaction) for transaction in transactions]
    
    async def update_transaction(
        self, 
        transaction_id: str, 
        transaction_data: TransactionUpdate
    ) -> Optional[TransactionResponse]:
        update_dict = transaction_data.model_dump(exclude_unset=True)
        if not update_dict:
            return await self.get_transaction(transaction_id)
        
        if "type" in update_dict and update_dict["type"]:
            update_dict["type"] = update_dict["type"].value
        
        updated_transaction = await self.repository.update(transaction_id, update_dict)
        if updated_transaction:
            return TransactionResponse(**updated_transaction)
        return None
    
    async def delete_transaction(self, transaction_id: str) -> bool:
        return await self.repository.delete(transaction_id)
