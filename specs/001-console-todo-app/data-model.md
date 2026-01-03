# Data Model: In-Memory Python Console Todo Application (Phase I)

## Todo Item Entity

**Entity Name**: Todo
**Description**: Represents a single todo task with essential attributes for tracking and management

### Fields
- **id**: Integer (auto-generated unique identifier for each todo item)
- **title**: String (the description or title of the todo item)
- **completed**: Boolean (indicates whether the todo item has been completed)

### Validation Rules
- **id**: Must be unique within the application session, auto-incremented
- **title**: Must be a non-empty string with maximum length of 500 characters
- **completed**: Must be a boolean value (True/False)

### State Transitions
- **Incomplete → Complete**: When user marks a todo as completed
- **Complete → Incomplete**: When user updates a completed todo (optional functionality)

## Todo List Entity

**Entity Name**: TodoList
**Description**: Collection container for Todo items, maintained in-memory during application session

### Fields
- **todos**: List of Todo objects (the collection of all todo items)
- **next_id**: Integer (counter for generating unique IDs for new todos)

### Validation Rules
- **todos**: Must maintain unique IDs across all items
- **next_id**: Must increment for each new todo added to prevent ID collisions

### Operations
- **Add**: Insert a new Todo with auto-generated unique ID
- **Remove**: Delete a Todo by ID
- **Update**: Modify existing Todo by ID
- **Find**: Retrieve Todo by ID
- **List All**: Return all Todos in the collection