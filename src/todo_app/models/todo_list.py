"""
TodoList model for the In-Memory Python Console Todo Application.

This module defines the TodoList class which manages a collection
of Todo items in memory.
"""

from typing import List, Optional
from .todo import Todo


class TodoList:
    """
    Represents a collection of Todo items maintained in memory.

    Attributes:
        todos (List[Todo]): List of all todo items
        next_id (int): Counter for generating unique IDs for new todos
    """

    def __init__(self):
        """Initialize an empty todo list with ID counter starting at 1."""
        self.todos: List[Todo] = []
        self.next_id: int = 1

    def add_todo(self, title: str) -> Todo:
        """
        Add a new todo to the list.

        Args:
            title (str): The title/description of the new todo

        Returns:
            Todo: The newly created todo item

        Raises:
            ValueError: If title is empty or invalid
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Todo title must be a non-empty string")

        # Create new todo with unique ID
        new_todo = Todo(id=self.next_id, title=title.strip())
        self.todos.append(new_todo)

        # Increment ID counter for next todo
        self.next_id += 1

        return new_todo

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a todo by its ID.

        Args:
            todo_id (int): The ID of the todo to retrieve

        Returns:
            Optional[Todo]: The todo if found, None otherwise
        """
        if not isinstance(todo_id, int) or todo_id < 0:
            raise ValueError("Todo ID must be a non-negative integer")

        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all todos in the list.

        Returns:
            List[Todo]: List of all todos
        """
        return self.todos.copy()

    def update_todo(self, todo_id: int, new_title: str) -> bool:
        """
        Update the title of an existing todo.

        Args:
            todo_id (int): The ID of the todo to update
            new_title (str): The new title for the todo

        Returns:
            bool: True if update was successful, False if todo not found
        """
        if not isinstance(todo_id, int) or todo_id < 0:
            raise ValueError("Todo ID must be a non-negative integer")

        if not isinstance(new_title, str) or not new_title.strip():
            raise ValueError("Todo title must be a non-empty string")

        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.update_title(new_title)
            return True
        return False

    def mark_complete(self, todo_id: int) -> bool:
        """
        Mark a todo as completed.

        Args:
            todo_id (int): The ID of the todo to mark as complete

        Returns:
            bool: True if marking complete was successful, False if todo not found
        """
        if not isinstance(todo_id, int) or todo_id < 0:
            raise ValueError("Todo ID must be a non-negative integer")

        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.complete()
            return True
        return False

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo from the list.

        Args:
            todo_id (int): The ID of the todo to delete

        Returns:
            bool: True if deletion was successful, False if todo not found
        """
        if not isinstance(todo_id, int) or todo_id < 0:
            raise ValueError("Todo ID must be a non-negative integer")

        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                del self.todos[i]
                return True
        return False

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new todo.

        Returns:
            int: The next available ID
        """
        return self.next_id