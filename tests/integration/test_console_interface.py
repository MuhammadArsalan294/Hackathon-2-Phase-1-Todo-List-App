"""
Integration tests for the ConsoleInterface in the In-Memory Python Console Todo Application.
"""

import io
import sys
from unittest.mock import patch, MagicMock
import pytest
from src.todo_app.services.todo_service import TodoService
from src.todo_app.cli.console_interface import ConsoleInterface


class TestConsoleInterface:
    """Integration tests for the ConsoleInterface."""

    def setup_method(self):
        """Set up a fresh service and interface for each test."""
        self.service = TodoService()
        self.interface = ConsoleInterface(self.service)

    def test_add_todo_integration(self):
        """Test adding a todo through the console interface."""
        with patch('builtins.input', side_effect=['Test todo description']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.interface.handle_add_todo()

                # Check that the todo was added to the service
                todos = self.service.get_all_todos()
                assert len(todos) == 1
                assert todos[0].title == "Test todo description"

                # Check that the output was correct
                output = mock_stdout.getvalue()
                assert "Successfully added todo" in output

    def test_view_todos_integration_empty(self):
        """Test viewing todos when the list is empty."""
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            self.interface.handle_view_todos()

            output = mock_stdout.getvalue()
            assert "No todos found" in output

    def test_view_todos_integration_with_items(self):
        """Test viewing todos when the list has items."""
        # Add some todos first
        todo1 = self.service.add_todo("First todo")
        todo2 = self.service.add_todo("Second todo")

        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            self.interface.handle_view_todos()

            output = mock_stdout.getvalue()
            assert str(todo1.id) in output
            assert str(todo2.id) in output
            assert "First todo" in output
            assert "Second todo" in output

    def test_update_todo_integration(self):
        """Test updating a todo through the console interface."""
        # Add a todo first
        original_todo = self.service.add_todo("Original title")

        with patch('builtins.input', side_effect=[str(original_todo.id), "Updated title"]):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.interface.handle_update_todo()

                # Check that the todo was updated
                updated_todo = self.service.get_todo_by_id(original_todo.id)
                assert updated_todo.title == "Updated title"

                # Check that the output was correct
                output = mock_stdout.getvalue()
                assert "Successfully updated todo" in output

    def test_mark_complete_integration(self):
        """Test marking a todo as complete through the console interface."""
        # Add a todo first
        todo = self.service.add_todo("Test todo")
        assert todo.completed is False

        with patch('builtins.input', side_effect=[str(todo.id)]):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.interface.handle_mark_complete()

                # Check that the todo was marked as complete
                updated_todo = self.service.get_todo_by_id(todo.id)
                assert updated_todo.completed is True

                # Check that the output was correct
                output = mock_stdout.getvalue()
                assert "Successfully marked todo" in output

    def test_delete_todo_integration(self):
        """Test deleting a todo through the console interface."""
        # Add a todo first
        todo = self.service.add_todo("Test todo")
        original_count = len(self.service.get_all_todos())
        assert original_count == 1

        with patch('builtins.input', side_effect=[str(todo.id)]):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.interface.handle_delete_todo()

                # Check that the todo was deleted
                new_count = len(self.service.get_all_todos())
                assert new_count == 0
                assert self.service.get_todo_by_id(todo.id) is None

                # Check that the output was correct
                output = mock_stdout.getvalue()
                assert "Successfully deleted todo" in output

    def test_add_todo_empty_input(self):
        """Test adding a todo with empty input."""
        with patch('builtins.input', side_effect=['']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.interface.handle_add_todo()

                output = mock_stdout.getvalue()
                assert "Error: Todo description cannot be empty" in output

    def test_update_todo_invalid_id(self):
        """Test updating a todo with an invalid ID."""
        with patch('builtins.input', side_effect=['999', 'New title']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.interface.handle_update_todo()

                output = mock_stdout.getvalue()
                assert "Error: Todo with ID 999 not found" in output

    def test_update_todo_empty_new_title(self):
        """Test updating a todo with empty new title."""
        # Add a todo first
        todo = self.service.add_todo("Original title")

        with patch('builtins.input', side_effect=[str(todo.id), '']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.interface.handle_update_todo()

                output = mock_stdout.getvalue()
                assert "Error: Todo title cannot be empty" in output

    def test_mark_complete_invalid_id(self):
        """Test marking complete with an invalid ID."""
        with patch('builtins.input', side_effect=['999']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.interface.handle_mark_complete()

                output = mock_stdout.getvalue()
                assert "Error: Todo with ID 999 not found" in output

    def test_delete_todo_invalid_id(self):
        """Test deleting a todo with an invalid ID."""
        with patch('builtins.input', side_effect=['999']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.interface.handle_delete_todo()

                output = mock_stdout.getvalue()
                assert "Error: Todo with ID 999 not found" in output