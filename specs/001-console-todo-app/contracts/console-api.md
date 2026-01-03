# API Contracts: In-Memory Python Console Todo Application (Phase I)

## Console Interface Contracts

### Add Todo Operation
- **Command**: User selects option 1 or types "add"
- **Input**: Todo description string (max 500 characters)
- **Output**: Success message with assigned ID or error message
- **Error Cases**: Empty description, system errors

### View Todos Operation
- **Command**: User selects option 2 or types "view"
- **Input**: None
- **Output**: Formatted list of all todos with IDs, descriptions, and completion status
- **Error Cases**: No todos exist

### Update Todo Operation
- **Command**: User selects option 3 or types "update"
- **Input**: Todo ID and new description string
- **Output**: Success confirmation or error message
- **Error Cases**: Invalid ID, empty description, todo not found

### Mark Complete Operation
- **Command**: User selects option 4 or types "complete"
- **Input**: Todo ID
- **Output**: Success confirmation or error message
- **Error Cases**: Invalid ID, todo not found

### Delete Todo Operation
- **Command**: User selects option 5 or types "delete"
- **Input**: Todo ID
- **Output**: Success confirmation or error message
- **Error Cases**: Invalid ID, todo not found

### Exit Operation
- **Command**: User selects option 6 or types "exit"
- **Input**: None
- **Output**: Application termination with cleanup
- **Error Cases**: None