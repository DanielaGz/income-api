from typing import List, Optional
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from app.core.repositories.mongodb.category_repository import CategoryRepository

class CategoryService:
    
    def __init__(self, repository: CategoryRepository):
        self.repository = repository
    
    async def create_category(self, category_data: CategoryCreate) -> CategoryResponse:
        category_dict = category_data.model_dump()
        category_dict["type"] = category_data.type.value
        category_dict["group"] = category_data.group.value
        created_category = await self.repository.create(category_dict)
        return CategoryResponse(**created_category)
    
    async def get_category(self, category_id: str) -> Optional[CategoryResponse]:
        category = await self.repository.get_by_id(category_id)
        if category:
            return CategoryResponse(**category)
        return None
    
    async def get_all_categories(
        self, 
        category_type: Optional[str] = None,
        group: Optional[str] = None
    ) -> List[CategoryResponse]:
        if category_type:
            categories = await self.repository.find_by_type(category_type)
        elif group:
            categories = await self.repository.find_by_group(group)
        else:
            categories = await self.repository.get_all()
        
        return [CategoryResponse(**category) for category in categories]
    
    async def update_category(
        self, 
        category_id: str, 
        category_data: CategoryUpdate
    ) -> Optional[CategoryResponse]:
        update_dict = category_data.model_dump(exclude_unset=True)
        if not update_dict:
            return await self.get_category(category_id)
        
        if "type" in update_dict and update_dict["type"]:
            update_dict["type"] = update_dict["type"].value
        if "group" in update_dict and update_dict["group"]:
            update_dict["group"] = update_dict["group"].value
        
        updated_category = await self.repository.update(category_id, update_dict)
        if updated_category:
            return CategoryResponse(**updated_category)
        return None
    
    async def delete_category(self, category_id: str) -> bool:
        return await self.repository.delete(category_id)
