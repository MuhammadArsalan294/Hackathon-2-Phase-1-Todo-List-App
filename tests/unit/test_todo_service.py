"""
Unit tests for the TodoService in the In-Memory Python Console Todo Application.
"""

import pytest
from src.todo_app.services.todo_service import TodoService
from src.todo_app.models.todo import Todo


class TestTodoService:
    """Unit tests for the TodoService."""

    def test_initialization(self):
        """Test that TodoService initializes with an empty todo list."""
        service = TodoService()
        todos = service.get_all_todos()
        assert len(todos) == 0

    def test_add_todo(self):
        """Test adding a new todo."""
        service = TodoService()
        todo = service.add_todo("Test todo")

        assert isinstance(todo, Todo)
        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.completed is False

        # Verify the todo is in the list
        todos = service.get_all_todos()
        assert len(todos) == 1
        assert todos[0].id == 1
        assert todos[0].title == "Test todo"

    def test_add_todo_long_title(self):
        """Test that adding a todo with a title longer than 500 chars raises ValueError."""
        service = TodoService()
        long_title = "A" * 501  # 501 characters

        with pytest.raises(ValueError):
            service.add_todo(long_title)

    def test_add_todo_empty_title(self):
        """Test that adding a todo with empty title raises ValueError."""
        service = TodoService()

        with pytest.raises(ValueError):
            service.add_todo("")

    def test_add_todo_whitespace_title(self):
        """Test that adding a todo with whitespace-only title raises ValueError."""
        service = TodoService()

        with pytest.raises(ValueError):
            service.add_todo("   ")

    def test_get_all_todos_empty(self):
        """Test getting all todos when the list is empty."""
        service = TodoService()
        todos = service.get_all_todos()
        assert len(todos) == 0

    def test_get_all_todos_with_items(self):
        """Test getting all todos when the list has items."""
        service = TodoService()
        service.add_todo("Todo 1")
        service.add_todo("Todo 2")

        todos = service.get_all_todos()
        assert len(todos) == 2
        assert todos[0].title == "Todo 1"
        assert todos[1].title == "Todo 2"

    def test_update_todo_exists(self):
        """Test updating an existing todo."""
        service = TodoService()
        original_todo = service.add_todo("Original title")
        original_id = original_todo.id

        success = service.update_todo(original_id, "Updated title")

        assert success is True

        # Verify the todo was updated
        updated_todo = service.get_todo_by_id(original_id)
        assert updated_todo.title == "Updated title"

    def test_update_todo_not_exists(self):
        """Test updating a non-existent todo."""
        service = TodoService()

        success = service.update_todo(999, "Updated title")

        assert success is False

    def test_update_todo_long_title(self):
        """Test that updating a todo with a title longer than 500 chars raises ValueError."""
        service = TodoService()
        todo = service.add_todo("Original title")

        long_title = "A" * 501  # 501 characters

        with pytest.raises(ValueError):
            service.update_todo(todo.id, long_title)

    def test_update_todo_empty_title(self):
        """Test that updating a todo with empty title raises ValueError."""
        service = TodoService()
        todo = service.add_todo("Original title")

        with pytest.raises(ValueError):
            service.update_todo(todo.id, "")

    def test_mark_complete_exists(self):
        """Test marking an existing todo as complete."""
        service = TodoService()
        todo = service.add_todo("Test todo")
        assert todo.completed is False

        success = service.mark_complete(todo.id)

        assert success is True

        # Verify the todo was marked as complete
        updated_todo = service.get_todo_by_id(todo.id)
        assert updated_todo.completed is True

    def test_mark_complete_not_exists(self):
        """Test marking a non-existent todo as complete."""
        service = TodoService()

        success = service.mark_complete(999)

        assert success is False

    def test_delete_todo_exists(self):
        """Test deleting an existing todo."""
        service = TodoService()
        todo = service.add_todo("Test todo")
        original_count = len(service.get_all_todos())

        success = service.delete_todo(todo.id)

        assert success is True

        # Verify the todo was deleted
        new_count = len(service.get_all_todos())
        assert new_count == original_count - 1
        assert service.get_todo_by_id(todo.id) is None

    def test_delete_todo_not_exists(self):
        """Test deleting a non-existent todo."""
        service = TodoService()

        success = service.delete_todo(999)

        assert success is False

    def test_get_todo_by_id_exists(self):
        """Test getting a todo by ID that exists."""
        service = TodoService()
        added_todo = service.add_todo("Test todo")

        retrieved_todo = service.get_todo_by_id(added_todo.id)

        assert retrieved_todo is not None
        assert retrieved_todo.id == added_todo.id
        assert retrieved_todo.title == added_todo.title

    def test_get_todo_by_id_not_exists(self):
        """Test getting a todo by ID that doesn't exist."""
        service = TodoService()

        retrieved_todo = service.get_todo_by_id(999)

        assert retrieved_todo is None

    def test_get_todo_by_id_negative_id(self):
        """Test getting a todo by negative ID raises ValueError."""
        service = TodoService()

        with pytest.raises(ValueError):
            service.get_todo_by_id(-1)

    def test_mark_complete_negative_id(self):
        """Test marking complete with negative ID raises ValueError."""
        service = TodoService()

        with pytest.raises(ValueError):
            service.mark_complete(-1)

    def test_delete_todo_negative_id(self):
        """Test deleting with negative ID raises ValueError."""
        service = TodoService()

        with pytest.raises(ValueError):
            service.delete_todo(-1)

    def test_update_todo_negative_id(self):
        """Test updating with negative ID raises ValueError."""
        service = TodoService()

        with pytest.raises(ValueError):
            service.update_todo(-1, "New title")