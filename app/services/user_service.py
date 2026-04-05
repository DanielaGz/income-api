from typing import List, Optional
from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.core.repositories.mongodb.user_repository import UserRepository
from app.core.security import hash_password

class UserService:
    
    def __init__(self, repository: UserRepository):
        self.repository = repository
    
    async def create_user(self, user_data: UserCreate) -> UserResponse:
        # Verificar si el email ya existe
        if await self.repository.email_exists(user_data.email):
            raise HTTPException(
                status_code=400, 
                detail="Email already registered"
            )
        
        user_dict = user_data.model_dump()
        # Hashear la contraseña antes de guardar
        user_dict["password"] = hash_password(user_data.password)
        
        try:
            created_user = await self.repository.create(user_dict)
        except DuplicateKeyError:
            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )
        
        return UserResponse(**created_user)
    
    async def get_user(self, user_id: str) -> Optional[UserResponse]:
        user = await self.repository.get_by_id(user_id)
        if user:
            return UserResponse(**user)
        return None
    
    async def get_all_users(self) -> List[UserResponse]:
        users = await self.repository.get_all()
        return [UserResponse(**user) for user in users]
    
    async def update_user(self, user_id: str, user_data: UserUpdate) -> Optional[UserResponse]:
        update_dict = user_data.model_dump(exclude_unset=True)
        if not update_dict:
            return await self.get_user(user_id)
        
        # Si se está actualizando el email, verificar que no esté en uso
        if "email" in update_dict:
            existing_user = await self.repository.get_by_email(update_dict["email"])
            if existing_user and existing_user["_id"] != user_id:
                raise HTTPException(
                    status_code=400,
                    detail="Email already in use"
                )
        
        # Si se está actualizando la contraseña, hashearla
        if "password" in update_dict:
            update_dict["password"] = hash_password(update_dict["password"])
        
        updated_user = await self.repository.update(user_id, update_dict)
        if updated_user:
            return UserResponse(**updated_user)
        return None
    
    async def delete_user(self, user_id: str) -> bool:
        return await self.repository.delete(user_id)
