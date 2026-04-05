## Context

The Income API is a greenfield FastAPI backend for budget management. Current state: basic project structure with FastAPI, Python, and configuration for MongoDB. This design establishes the foundational architecture supporting CRUD operations for users, transactions, and categories while maintaining flexibility for future database migrations.

## Goals / Non-Goals

**Goals:**
- Implement hexagonal architecture with clear separation between domain, application, and infrastructure layers
- Create repository interfaces with MongoDB implementation that can be swapped for other databases
- Establish RESTful API endpoints for all three collections (users, transactions, categories)
- Maintain clean, simple code with minimal dependencies
- Support efficient queries for dashboard data retrieval

**Non-Goals:**
- Authentication/authorization (future iteration)
- Complex querying or analytics (future iteration)
- Multiple database implementations in parallel (only MongoDB initially)

## Decisions

### 1. Hexagonal Architecture with Repository Pattern

**Decision:** Use hexagonal architecture with repository interfaces in the domain layer and MongoDB implementations in the infrastructure layer.

**Rationale:** This allows database switching without changing business logic. The repository pattern provides a clean abstraction that can be easily replaced.

**Alternatives considered:**
- Direct database access: Rejected due to tight coupling and difficulty in testing
- ORM with models: Rejected to avoid unnecessary complexity and maintain flexibility

**Structure:**
```
app/
├── core/
│   ├── repositories/
│   │   ├── base.py (interface definitions)
│   │   ├── mongodb/
│   │   │   ├── user_repository.py
│   │   │   ├── transaction_repository.py
│   │   │   └── category_repository.py
│   ├── database.py (connection management)
├── schemas/
│   ├── user.py
│   ├── transaction.py
│   └── category.py
├── services/
│   ├── user_service.py
│   ├── transaction_service.py
│   └── category_service.py
├── routes/
│   ├── users.py
│   ├── transactions.py
│   └── categories.py
└── main.py
```

### 2. MongoDB Collection Schema

**Decision:** Use three collections (users, transactions, categories) with the schema provided by the user.

**Rationale:** Separating transactions by type into a single collection with type field provides flexibility and simplifies queries. Categories collection enables dynamic category management.

**Collections:**
- `users`: User profiles with currency preference
- `transactions`: All financial movements with type (income/expense/saving) and category reference
- `categories`: Reusable categories with type classification and grouping

### 3. API Route Structure

**Decision:** RESTful routes following standard conventions:
- `GET /users`, `POST /users`, `GET /users/{id}`, `PUT /users/{id}`, `DELETE /users/{id}`
- `GET /transactions`, `POST /transactions`, `GET /transactions/{id}`, `PUT /transactions/{id}`, `DELETE /transactions/{id}`
- `GET /categories`, `POST /categories`, `GET /categories/{id}`, `PUT /categories/{id}`, `DELETE /categories/{id}`

**Rationale:** Standard REST conventions are predictable and well-understood. Each resource follows the same pattern for consistency.

### 4. Dependency Injection for Repositories

**Decision:** Use FastAPI's dependency injection to provide repository instances to route handlers.

**Rationale:** This enables easy testing with mock repositories and allows runtime repository selection for future database switching.

### 5. Pydantic Schemas for Validation

**Decision:** Separate schemas for request/response validation from database models.

**Rationale:** Decouples API contract from database structure, allowing independent evolution. Pydantic provides automatic validation and serialization.

## Risks / Trade-offs

**Risk:** Repository abstraction adds complexity for a single database implementation  
→ **Mitigation:** Keep interfaces simple with standard CRUD methods. The flexibility justifies the minimal overhead.

**Risk:** MongoDB ObjectId serialization complexity in FastAPI  
→ **Mitigation:** Use custom Pydantic validators and serializers for ObjectId fields, converting to strings in API responses.

**Risk:** No query optimization for dashboard aggregations initially  
→ **Mitigation:** Start with simple queries. Add indexes and aggregation pipelines in future iterations when performance requirements are clearer.

**Trade-off:** No soft deletes initially  
→ **Accepted:** Hard deletes simplify initial implementation. Can add soft delete pattern in future if needed.

**Trade-off:** No pagination on list endpoints initially  
→ **Accepted:** Implement basic list endpoints first. Add pagination when data volume requires it.
