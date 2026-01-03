# In-Memory Python Console Todo Application

A simple, in-memory todo application with an enhanced console interface built in Python.

## Features

- Add new todo items
- View all todo items
- Update existing todo items
- Mark todo items as complete
- Delete todo items
- All data stored in memory only (no persistence)
- Enhanced UI with color-coded interface for better user experience

## Prerequisites

- Python 3.13+
- UV package manager (optional, for virtual environment management)

## Setup

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if any external dependencies are added in the future):
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To run the application, execute the following command from the project root:

```bash
python -m src.todo_app.main
```

## Enhanced UI Features

The application features an enhanced console interface with:
- **Colored menu options** (cyan for menu items) to distinguish them from other text
- **Colored prompts** (blue) for easy navigation
- **Visual distinction for todo statuses**:
  - Pending tasks in yellow for visibility
  - Completed tasks in green with strikethrough formatting
- **Error messages** displayed in red for clear visibility
- **Success messages** in green for positive feedback
- **Clear section separators** using lines to divide different sections
- **Consistent indentation and spacing** for readability

## Usage

Once the application is running, you will see a menu with the following options:

1. **Add a new todo**: Enter a description for a new todo item
2. **View all todos**: Display all existing todo items with their status
3. **Update a todo**: Change the description of an existing todo item
4. **Mark todo as complete**: Mark a todo item as completed
5. **Delete a todo**: Remove a todo item from the list
6. **Exit**: Quit the application

## Project Structure

```
src/
├── todo_app/                 # Main application package
│   ├── __init__.py
│   ├── main.py               # Application entry point
│   ├── config.py             # Configuration settings
│   ├── models/               # Data models
│   │   ├── __init__.py
│   │   ├── todo.py           # Todo model
│   │   └── todo_list.py      # Todo list model
│   ├── services/             # Business logic
│   │   ├── __init__.py
│   │   └── todo_service.py   # Todo service
│   └── cli/                  # Console interface
│       ├── __init__.py
│       └── console_interface.py
```

## Architecture

The application follows a clean architecture pattern:

- **Models**: Define the data structures (Todo, TodoList)
- **Services**: Handle business logic (TodoService)
- **CLI**: Handle user interaction (ConsoleInterface)

## Testing

To run tests:

```bash
pytest tests/
```

## Notes

- All data is stored in memory only and will be lost when the application exits
- The application uses only Python standard library dependencies
- Console interface provides clear feedback for all operations
- Input validation prevents common errors
- Enhanced UI uses ANSI color codes for better visual experience (works in most modern terminals)
- Developer logging has been disabled for clean console output in Phase I"# Hackathon-2-Phase-1-Todo-List-App" 
