"""
Todo service for the In-Memory Python Console Todo Application.

This module provides business logic for todo operations.
"""

from typing import List, Optional
from ..models.todo_list import TodoList
from ..models.todo import Todo


class TodoService:
    """
    Service class that handles business logic for todo operations.

    This service manages the interaction between the CLI interface
    and the underlying data models.
    """

    def __init__(self):
        """Initialize the todo service with a new todo list."""
        self.todo_list = TodoList()

    def add_todo(self, title: str) -> Todo:
        """
        Add a new todo item.

        Args:
            title (str): The title of the new todo item

        Returns:
            Todo: The newly created todo item

        Raises:
            ValueError: If the title is invalid
        """
        # Validate title length
        if len(title) > 500:
            raise ValueError("Todo title exceeds maximum length of 500 characters")

        return self.todo_list.add_todo(title)

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todo items.

        Returns:
            List[Todo]: List of all todo items
        """
        return self.todo_list.get_all_todos()

    def update_todo(self, todo_id: int, new_title: str) -> bool:
        """
        Update the title of an existing todo item.

        Args:
            todo_id (int): The ID of the todo to update
            new_title (str): The new title for the todo

        Returns:
            bool: True if update was successful, False if todo not found

        Raises:
            ValueError: If the new title is invalid
        """
        # Validate title length
        if len(new_title) > 500:
            raise ValueError("Todo title exceeds maximum length of 500 characters")

        return self.todo_list.update_todo(todo_id, new_title)

    def mark_complete(self, todo_id: int) -> bool:
        """
        Mark a todo item as complete.

        Args:
            todo_id (int): The ID of the todo to mark complete

        Returns:
            bool: True if marking complete was successful, False if todo not found
        """
        return self.todo_list.mark_complete(todo_id)

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item.

        Args:
            todo_id (int): The ID of the todo to delete

        Returns:
            bool: True if deletion was successful, False if todo not found
        """
        return self.todo_list.delete_todo(todo_id)

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Get a specific todo by its ID.

        Args:
            todo_id (int): The ID of the todo to retrieve

        Returns:
            Optional[Todo]: The todo if found, None otherwise
        """
        return self.todo_list.get_todo_by_id(todo_id)