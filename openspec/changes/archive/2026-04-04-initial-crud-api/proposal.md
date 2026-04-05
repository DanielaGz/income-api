## Why

This change establishes the foundational API for the Income Dashboard backend, enabling users to manage their budget data through a clean, maintainable interface. We need a robust backend that supports future growth while maintaining simplicity and code quality.

## What Changes

- Create RESTful CRUD endpoints for users, transactions, and categories
- Implement hexagonal architecture with repository pattern for database abstraction
- Set up MongoDB as the initial database implementation with easy migration path to other databases
- Establish FastAPI route structure with proper request/response schemas
- Implement domain models and service layer following clean architecture principles

## Capabilities

### New Capabilities
- `user-management`: CRUD operations for user accounts including name, email, currency preferences
- `transaction-management`: CRUD operations for financial transactions (income, expenses, savings) with categorization
- `category-management`: CRUD operations for transaction categories with type classification (income/expense/saving) and grouping (needs/wants/savings)
- `database-abstraction`: Repository interfaces and MongoDB implementation supporting hexagonal architecture for database flexibility

### Modified Capabilities
<!-- No existing capabilities are being modified -->

## Impact

- New FastAPI routes in `app/routes/` for users, transactions, and categories
- New domain models and schemas in `app/schemas/`
- New service layer in `app/services/`
- New repository interfaces and MongoDB implementations in `app/core/repositories/`
- MongoDB connection configuration and dependency injection setup
- Database models aligned with collections: users, transactions, categories
