from app.core.repositories.mongodb.user_repository import UserRepository
from app.core.repositories.mongodb.transaction_repository import TransactionRepository
from app.core.repositories.mongodb.category_repository import CategoryRepository
from app.services.user_service import UserService
from app.services.transaction_service import TransactionService
from app.services.category_service import CategoryService

# Repository dependencies
def get_user_repository() -> UserRepository:
    return UserRepository()

def get_transaction_repository() -> TransactionRepository:
    return TransactionRepository()

def get_category_repository() -> CategoryRepository:
    return CategoryRepository()

# Service dependencies
def get_user_service(repository: UserRepository = None) -> UserService:
    if repository is None:
        repository = get_user_repository()
    return UserService(repository)

def get_transaction_service(repository: TransactionRepository = None) -> TransactionService:
    if repository is None:
        repository = get_transaction_repository()
    return TransactionService(repository)

def get_category_service(repository: CategoryRepository = None) -> CategoryService:
    if repository is None:
        repository = get_category_repository()
    return CategoryService(repository)
