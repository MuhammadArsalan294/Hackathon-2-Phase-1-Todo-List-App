"""
Unit tests for the Todo model in the In-Memory Python Console Todo Application.
"""

import pytest
from src.todo_app.models.todo import Todo


class TestTodo:
    """Unit tests for the Todo model."""

    def test_todo_creation_valid(self):
        """Test creating a valid Todo instance."""
        todo = Todo(id=1, title="Test todo", completed=False)
        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.completed is False

    def test_todo_creation_defaults(self):
        """Test creating a Todo with default completed status."""
        todo = Todo(id=1, title="Test todo")
        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.completed is False

    def test_todo_creation_completed_true(self):
        """Test creating a Todo with completed status as True."""
        todo = Todo(id=1, title="Test todo", completed=True)
        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.completed is True

    def test_todo_invalid_id_negative(self):
        """Test that creating a Todo with negative ID raises ValueError."""
        with pytest.raises(ValueError):
            Todo(id=-1, title="Test todo")

    def test_todo_invalid_id_not_integer(self):
        """Test that creating a Todo with non-integer ID raises TypeError."""
        with pytest.raises(TypeError):
            Todo(id="invalid", title="Test todo")

    def test_todo_invalid_title_empty(self):
        """Test that creating a Todo with empty title raises ValueError."""
        with pytest.raises(ValueError):
            Todo(id=1, title="")

    def test_todo_invalid_title_whitespace_only(self):
        """Test that creating a Todo with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError):
            Todo(id=1, title="   ")

    def test_todo_invalid_title_none(self):
        """Test that creating a Todo with None title raises TypeError."""
        with pytest.raises(TypeError):
            Todo(id=1, title=None)

    def test_todo_invalid_completed_not_boolean(self):
        """Test that creating a Todo with non-boolean completed raises ValueError."""
        with pytest.raises(ValueError):
            Todo(id=1, title="Test todo", completed="not_boolean")

    def test_complete_method(self):
        """Test the complete method sets completed status to True."""
        todo = Todo(id=1, title="Test todo", completed=False)
        assert todo.completed is False
        todo.complete()
        assert todo.completed is True

    def test_update_title_valid(self):
        """Test updating the title with a valid new title."""
        todo = Todo(id=1, title="Old title")
        assert todo.title == "Old title"
        todo.update_title("New title")
        assert todo.title == "New title"

    def test_update_title_empty(self):
        """Test that updating the title with empty string raises ValueError."""
        todo = Todo(id=1, title="Old title")
        with pytest.raises(ValueError):
            todo.update_title("")

    def test_update_title_whitespace_only(self):
        """Test that updating the title with whitespace-only string raises ValueError."""
        todo = Todo(id=1, title="Old title")
        with pytest.raises(ValueError):
            todo.update_title("   ")

    def test_update_title_none(self):
        """Test that updating the title with None raises TypeError."""
        todo = Todo(id=1, title="Old title")
        with pytest.raises(TypeError):
            todo.update_title(None)