from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from app.schemas.transaction import TransactionCreate, TransactionUpdate, TransactionResponse
from app.services.transaction_service import TransactionService
from app.core.repositories.mongodb.transaction_repository import TransactionRepository

router = APIRouter(prefix="/transactions", tags=["transactions"])

def get_transaction_service() -> TransactionService:
    repository = TransactionRepository()
    return TransactionService(repository)

@router.post("/", response_model=TransactionResponse, status_code=201)
async def create_transaction(
    transaction: TransactionCreate,
    service: TransactionService = Depends(get_transaction_service)
):
    return await service.create_transaction(transaction)

@router.get("/", response_model=List[TransactionResponse])
async def list_transactions(
    user_id: Optional[str] = Query(None),
    type: Optional[str] = Query(None),
    service: TransactionService = Depends(get_transaction_service)
):
    return await service.get_all_transactions(user_id=user_id, transaction_type=type)

@router.get("/{transaction_id}", response_model=TransactionResponse)
async def get_transaction(
    transaction_id: str,
    service: TransactionService = Depends(get_transaction_service)
):
    transaction = await service.get_transaction(transaction_id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction

@router.put("/{transaction_id}", response_model=TransactionResponse)
async def update_transaction(
    transaction_id: str,
    transaction_update: TransactionUpdate,
    service: TransactionService = Depends(get_transaction_service)
):
    transaction = await service.update_transaction(transaction_id, transaction_update)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction

@router.delete("/{transaction_id}")
async def delete_transaction(
    transaction_id: str,
    service: TransactionService = Depends(get_transaction_service)
):
    deleted = await service.delete_transaction(transaction_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"message": "Transaction deleted successfully"}
