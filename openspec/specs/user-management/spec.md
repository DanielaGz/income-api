```markdown
## ADDED Requirements

### Requirement: Create user
The system SHALL allow creating a new user with name, email, and currency preference.

#### Scenario: Successful user creation
- **WHEN** a POST request is made to `/users` with valid name, email, and currency
- **THEN** the system creates a user record and returns the user object with generated ID and timestamps

#### Scenario: User creation with missing required fields
- **WHEN** a POST request is made to `/users` with missing name or email
- **THEN** the system returns a 422 validation error

### Requirement: Retrieve user by ID
The system SHALL allow retrieving a specific user by their ID.

#### Scenario: Successful user retrieval
- **WHEN** a GET request is made to `/users/{id}` with a valid user ID
- **THEN** the system returns the user object with all fields

#### Scenario: User not found
- **WHEN** a GET request is made to `/users/{id}` with a non-existent ID
- **THEN** the system returns a 404 error

### Requirement: List all users
The system SHALL allow retrieving all users in the system.

#### Scenario: Successful users list retrieval
- **WHEN** a GET request is made to `/users`
- **THEN** the system returns an array of all user objects

#### Scenario: Empty users list
- **WHEN** a GET request is made to `/users` and no users exist
- **THEN** the system returns an empty array

### Requirement: Update user
The system SHALL allow updating an existing user's information.

#### Scenario: Successful user update
- **WHEN** a PUT request is made to `/users/{id}` with valid updated fields
- **THEN** the system updates the user record, updates the `updated_at` timestamp, and returns the updated user object

#### Scenario: Update non-existent user
- **WHEN** a PUT request is made to `/users/{id}` with a non-existent ID
- **THEN** the system returns a 404 error

### Requirement: Delete user
The system SHALL allow deleting a user from the system.

#### Scenario: Successful user deletion
- **WHEN** a DELETE request is made to `/users/{id}` with a valid user ID
- **THEN** the system deletes the user record and returns a success confirmation

#### Scenario: Delete non-existent user
- **WHEN** a DELETE request is made to `/users/{id}` with a non-existent ID
- **THEN** the system returns a 404 error

### Requirement: User data structure
The system SHALL store users with the following fields: _id (ObjectId), name (string), email (string), currency (string), created_at (datetime), updated_at (datetime).

#### Scenario: User object structure validation
- **WHEN** a user is created or retrieved
- **THEN** the user object contains all required fields with correct data types

```