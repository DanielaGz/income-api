from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from app.services.category_service import CategoryService
from app.core.repositories.mongodb.category_repository import CategoryRepository

router = APIRouter(prefix="/categories", tags=["categories"])

def get_category_service() -> CategoryService:
    repository = CategoryRepository()
    return CategoryService(repository)

@router.post("/", response_model=CategoryResponse, status_code=201)
async def create_category(
    category: CategoryCreate,
    service: CategoryService = Depends(get_category_service)
):
    return await service.create_category(category)

@router.get("/", response_model=List[CategoryResponse])
async def list_categories(
    type: Optional[str] = Query(None),
    group: Optional[str] = Query(None),
    service: CategoryService = Depends(get_category_service)
):
    return await service.get_all_categories(category_type=type, group=group)

@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(
    category_id: str,
    service: CategoryService = Depends(get_category_service)
):
    category = await service.get_category(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@router.put("/{category_id}", response_model=CategoryResponse)
async def update_category(
    category_id: str,
    category_update: CategoryUpdate,
    service: CategoryService = Depends(get_category_service)
):
    category = await service.update_category(category_id, category_update)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@router.delete("/{category_id}")
async def delete_category(
    category_id: str,
    service: CategoryService = Depends(get_category_service)
):
    deleted = await service.delete_category(category_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"message": "Category deleted successfully"}
