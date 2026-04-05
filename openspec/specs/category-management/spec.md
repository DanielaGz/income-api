```markdown
## ADDED Requirements

### Requirement: Create category
The system SHALL allow creating a new category with name, type, group, and icon.

#### Scenario: Successful category creation
- **WHEN** a POST request is made to `/categories` with valid name, type, group, and icon
- **THEN** the system creates a category record and returns the category object with generated ID

#### Scenario: Category creation with invalid type
- **WHEN** a POST request is made to `/categories` with a type not in ['income', 'expense', 'saving']
- **THEN** the system returns a 422 validation error

#### Scenario: Category creation with invalid group
- **WHEN** a POST request is made to `/categories` with a group not in ['needs', 'wants', 'savings']
- **THEN** the system returns a 422 validation error

#### Scenario: Category creation with missing required fields
- **WHEN** a POST request is made to `/categories` with missing name or type
- **THEN** the system returns a 422 validation error

### Requirement: Retrieve category by ID
The system SHALL allow retrieving a specific category by its ID.

#### Scenario: Successful category retrieval
- **WHEN** a GET request is made to `/categories/{id}` with a valid category ID
- **THEN** the system returns the category object with all fields

#### Scenario: Category not found
- **WHEN** a GET request is made to `/categories/{id}` with a non-existent ID
- **THEN** the system returns a 404 error

### Requirement: List all categories
The system SHALL allow retrieving all categories in the system.

#### Scenario: Successful categories list retrieval
- **WHEN** a GET request is made to `/categories`
- **THEN** the system returns an array of all category objects

#### Scenario: Empty categories list
- **WHEN** a GET request is made to `/categories` and no categories exist
- **THEN** the system returns an empty array

### Requirement: Filter categories by type
The system SHALL allow filtering categories by type (income, expense, saving).

#### Scenario: Retrieve categories by type
- **WHEN** a GET request is made to `/categories?type={type}`
- **THEN** the system returns only categories of that type

### Requirement: Filter categories by group
The system SHALL allow filtering categories by group (needs, wants, savings).

#### Scenario: Retrieve categories by group
- **WHEN** a GET request is made to `/categories?group={group}`
- **THEN** the system returns only categories of that group

### Requirement: Update category
The system SHALL allow updating an existing category's information.

#### Scenario: Successful category update
- **WHEN** a PUT request is made to `/categories/{id}` with valid updated fields
- **THEN** the system updates the category record and returns the updated category object

#### Scenario: Update non-existent category
- **WHEN** a PUT request is made to `/categories/{id}` with a non-existent ID
- **THEN** the system returns a 404 error

### Requirement: Delete category
The system SHALL allow deleting a category from the system.

#### Scenario: Successful category deletion
- **WHEN** a DELETE request is made to `/categories/{id}` with a valid category ID
- **THEN** the system deletes the category record and returns a success confirmation

#### Scenario: Delete non-existent category
- **WHEN** a DELETE request is made to `/categories/{id}` with a non-existent ID
- **THEN** the system returns a 404 error

### Requirement: Category data structure
The system SHALL store categories with the following fields: _id (ObjectId), name (string), type (string: 'income'|'expense'|'saving'), group (string: 'needs'|'wants'|'savings'), icon (string).

#### Scenario: Category object structure validation
- **WHEN** a category is created or retrieved
- **THEN** the category object contains all required fields with correct data types

```