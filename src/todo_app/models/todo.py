"""
Todo model for the In-Memory Python Console Todo Application.

This module defines the Todo class which represents a single todo item
with an ID, title, and completion status.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """
    Represents a single todo item.

    Attributes:
        id (int): Unique identifier for the todo item
        title (str): Description of the todo item
        completed (bool): Completion status of the todo item
    """

    id: int
    title: str
    completed: bool = False

    def __post_init__(self):
        """Validate the todo attributes after initialization."""
        if not isinstance(self.id, int):
            raise TypeError("ID must be an integer")
        if self.id < 0:
            raise ValueError("ID must be a non-negative integer")

        if not isinstance(self.title, str):
            raise TypeError("Title must be a string")
        if not self.title.strip():
            raise ValueError("Title must be a non-empty string")

        if not isinstance(self.completed, bool):
            raise ValueError("Completed must be a boolean value")

    def complete(self) -> None:
        """Mark the todo as completed."""
        self.completed = True

    def update_title(self, new_title: str) -> None:
        """Update the title of the todo item."""
        if not isinstance(new_title, str):
            raise TypeError("Title must be a string")
        if not new_title.strip():
            raise ValueError("Title must be a non-empty string")
        self.title = new_title.strip()