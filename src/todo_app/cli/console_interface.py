"""
Console interface for the In-Memory Python Console Todo Application.

This module handles user interaction through the console with enhanced UI.
"""

from typing import Optional
from ..services.todo_service import TodoService
from ..models.todo import Todo


class ConsoleInterface:
    """
    Console interface for interacting with the todo application.

    This class handles displaying menus, processing user input,
    and formatting output for the console with enhanced UI.
    """

    # ANSI color codes for enhanced UI
    COLORS = {
        'HEADER': '\033[95m',      # Purple
        'MENU': '\033[36m',        # Cyan
        'PROMPT': '\033[34m',      # Blue
        'SUCCESS': '\033[32m',     # Green
        'WARNING': '\033[93m',     # Yellow
        'ERROR': '\033[91m',       # Red
        'RESET': '\033[0m',        # Reset to default
        'BOLD': '\033[1m',
        'UNDERLINE': '\033[4m',
        'STRIKETHROUGH': '\033[9m' if hasattr(__builtins__, 'print') else ''
    }

    def __init__(self, todo_service: TodoService):
        """
        Initialize the console interface.

        Args:
            todo_service (TodoService): The service to handle todo operations
        """
        self.todo_service = todo_service

    def display_menu(self) -> None:
        """Display the main menu options to the user with enhanced UI."""
        print(f"\n{self.COLORS['HEADER']}" + "="*60 + f"{self.COLORS['RESET']}")
        print(f"{self.COLORS['HEADER']}{self.COLORS['BOLD']}In-Memory Python Console Todo Application{self.COLORS['RESET']}")
        print(f"{self.COLORS['HEADER']}" + "="*60 + f"{self.COLORS['RESET']}")
        print(f"{self.COLORS['MENU']}1. Add a new todo{self.COLORS['RESET']}")
        print(f"{self.COLORS['MENU']}2. View all todos{self.COLORS['RESET']}")
        print(f"{self.COLORS['MENU']}3. Update a todo{self.COLORS['RESET']}")
        print(f"{self.COLORS['MENU']}4. Mark todo as complete{self.COLORS['RESET']}")
        print(f"{self.COLORS['MENU']}5. Delete a todo{self.COLORS['RESET']}")
        print(f"{self.COLORS['MENU']}6. Exit{self.COLORS['RESET']}")
        print(f"{self.COLORS['HEADER']}" + "="*60 + f"{self.COLORS['RESET']}")

    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.

        Returns:
            str: The user's menu choice
        """
        try:
            choice = input(f"{self.COLORS['PROMPT']}Please select an option (1-6): {self.COLORS['RESET']}").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print(f"\n{self.COLORS['WARNING']}Application interrupted. Exiting...{self.COLORS['RESET']}")
            return "6"  # Return exit option

    def handle_add_todo(self) -> None:
        """Handle adding a new todo."""
        try:
            title = input(f"{self.COLORS['PROMPT']}Enter the todo description: {self.COLORS['RESET']}").strip()
            if not title:
                print(f"{self.COLORS['ERROR']}Error: Todo description cannot be empty.{self.COLORS['RESET']}")
                return

            todo = self.todo_service.add_todo(title)
            print(f"{self.COLORS['SUCCESS']}Successfully added todo with ID {todo.id}: {todo.title}{self.COLORS['RESET']}")
        except ValueError as e:
            print(f"{self.COLORS['ERROR']}Error: {e}{self.COLORS['RESET']}")
        except Exception as e:
            print(f"{self.COLORS['ERROR']}Unexpected error occurred while adding todo: {e}{self.COLORS['RESET']}")

    def handle_view_todos(self) -> None:
        """Handle viewing all todos."""
        todos = self.todo_service.get_all_todos()

        if not todos:
            print(f"{self.COLORS['WARNING']}No todos found.{self.COLORS['RESET']}")
            return

        print(f"\n{self.COLORS['HEADER']}{self.COLORS['BOLD']}All Todos:{self.COLORS['RESET']}")
        print(f"{self.COLORS['HEADER']}" + "-" * 70 + f"{self.COLORS['RESET']}")
        for todo in todos:
            if todo.completed:
                status = f"{self.COLORS['SUCCESS']}✓{self.COLORS['RESET']}"
                title = f"{self.COLORS['SUCCESS']}{self.COLORS['STRIKETHROUGH']}{todo.title}{self.COLORS['RESET']}"
            else:
                status = f"{self.COLORS['WARNING']}○{self.COLORS['RESET']}"
                title = f"{self.COLORS['WARNING']}{todo.title}{self.COLORS['RESET']}"
            print(f"[{status}] {self.COLORS['MENU']}ID: {todo.id}{self.COLORS['RESET']} - {title}")
        print(f"{self.COLORS['HEADER']}" + "-" * 70 + f"{self.COLORS['RESET']}")

    def handle_update_todo(self) -> None:
        """Handle updating a todo."""
        try:
            todo_id_str = input(f"{self.COLORS['PROMPT']}Enter the ID of the todo to update: {self.COLORS['RESET']}").strip()
            todo_id = int(todo_id_str)

            # Check if todo exists
            existing_todo = self.todo_service.get_todo_by_id(todo_id)
            if not existing_todo:
                print(f"{self.COLORS['ERROR']}Error: Todo with ID {todo_id} not found.{self.COLORS['RESET']}")
                return

            new_title = input(f"{self.COLORS['PROMPT']}Enter new title for todo (current: '{existing_todo.title}'): {self.COLORS['RESET']}").strip()
            if not new_title:
                print(f"{self.COLORS['ERROR']}Error: Todo title cannot be empty.{self.COLORS['RESET']}")
                return

            success = self.todo_service.update_todo(todo_id, new_title)
            if success:
                print(f"{self.COLORS['SUCCESS']}Successfully updated todo with ID {todo_id}{self.COLORS['RESET']}")
            else:
                print(f"{self.COLORS['ERROR']}Error: Failed to update todo with ID {todo_id}{self.COLORS['RESET']}")
        except ValueError as e:
            if "invalid literal" in str(e):
                print(f"{self.COLORS['ERROR']}Error: Please enter a valid number for the todo ID.{self.COLORS['RESET']}")
            else:
                print(f"{self.COLORS['ERROR']}Error: {e}{self.COLORS['RESET']}")
        except Exception as e:
            print(f"{self.COLORS['ERROR']}Unexpected error occurred while updating todo: {e}{self.COLORS['RESET']}")

    def handle_mark_complete(self) -> None:
        """Handle marking a todo as complete."""
        try:
            todo_id_str = input(f"{self.COLORS['PROMPT']}Enter the ID of the todo to mark as complete: {self.COLORS['RESET']}").strip()
            todo_id = int(todo_id_str)

            success = self.todo_service.mark_complete(todo_id)
            if success:
                print(f"{self.COLORS['SUCCESS']}Successfully marked todo with ID {todo_id} as complete{self.COLORS['RESET']}")
            else:
                print(f"{self.COLORS['ERROR']}Error: Todo with ID {todo_id} not found{self.COLORS['RESET']}")
        except ValueError as e:
            if "invalid literal" in str(e):
                print(f"{self.COLORS['ERROR']}Error: Please enter a valid number for the todo ID.{self.COLORS['RESET']}")
            else:
                print(f"{self.COLORS['ERROR']}Error: {e}{self.COLORS['RESET']}")
        except Exception as e:
            print(f"{self.COLORS['ERROR']}Unexpected error occurred while marking todo as complete: {e}{self.COLORS['RESET']}")

    def handle_delete_todo(self) -> None:
        """Handle deleting a todo."""
        try:
            todo_id_str = input(f"{self.COLORS['PROMPT']}Enter the ID of the todo to delete: {self.COLORS['RESET']}").strip()
            todo_id = int(todo_id_str)

            success = self.todo_service.delete_todo(todo_id)
            if success:
                print(f"{self.COLORS['SUCCESS']}Successfully deleted todo with ID {todo_id}{self.COLORS['RESET']}")
            else:
                print(f"{self.COLORS['ERROR']}Error: Todo with ID {todo_id} not found{self.COLORS['RESET']}")
        except ValueError as e:
            if "invalid literal" in str(e):
                print(f"{self.COLORS['ERROR']}Error: Please enter a valid number for the todo ID.{self.COLORS['RESET']}")
            else:
                print(f"{self.COLORS['ERROR']}Error: {e}{self.COLORS['RESET']}")
        except Exception as e:
            print(f"{self.COLORS['ERROR']}Unexpected error occurred while deleting todo: {e}{self.COLORS['RESET']}")

    def run(self) -> None:
        """Run the main application loop."""
        print(f"{self.COLORS['HEADER']}{self.COLORS['BOLD']}Welcome to the In-Memory Python Console Todo Application!{self.COLORS['RESET']}")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.handle_add_todo()
            elif choice == "2":
                self.handle_view_todos()
            elif choice == "3":
                self.handle_update_todo()
            elif choice == "4":
                self.handle_mark_complete()
            elif choice == "5":
                self.handle_delete_todo()
            elif choice == "6":
                print(f"{self.COLORS['SUCCESS']}{self.COLORS['BOLD']}Thank you for using the Todo Application. Goodbye!{self.COLORS['RESET']}")
                break
            else:
                print(f"{self.COLORS['ERROR']}Invalid choice. Please select a number between 1 and 6.{self.COLORS['RESET']}")

            # Pause to let user see the result before showing the menu again
            input(f"\n{self.COLORS['PROMPT']}Press Enter to continue...{self.COLORS['RESET']}")