"""
Main entry point for the In-Memory Python Console Todo Application.

This module initializes the application and starts the console interface.
"""

import logging
from .services.todo_service import TodoService
from .cli.console_interface import ConsoleInterface


def setup_logging():
    """Set up logging configuration - disabled for Phase I to avoid console clutter."""
    # Disable console logging for Phase I to maintain clean UI
    # Logging can be re-enabled in future phases if needed
    logging.disable(logging.CRITICAL)


def main():
    """Main function to run the todo application."""
    # Set up logging (disabled for Phase I)
    setup_logging()

    # Initialize the todo service
    todo_service = TodoService()

    # Initialize the console interface
    console_interface = ConsoleInterface(todo_service)

    # Run the application
    try:
        console_interface.run()
    except Exception as e:
        print(f"Application error: {e}")
        raise


if __name__ == "__main__":
    main()