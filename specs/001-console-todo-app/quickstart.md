# Quickstart: In-Memory Python Console Todo Application (Phase I)

## Prerequisites
- Python 3.13+
- UV package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync` (or `pip install -r requirements.txt`)

## Running the Application
```bash
python -m src.todo_app.main
```

## Using the Application
1. The application will display a menu with options:
   - 1. Add a new todo
   - 2. View all todos
   - 3. Update a todo
   - 4. Mark todo as complete
   - 5. Delete a todo
   - 6. Exit

2. Select an option by entering the corresponding number
3. Follow the prompts to complete the operation

## Example Usage
- To add a todo: Select option 1, then enter the todo description
- To view todos: Select option 2 to see all current todos
- To mark complete: Select option 4, then enter the todo ID
- To exit: Select option 6

## Testing
Run the tests using pytest:
```bash
pytest tests/
```