"""
Configuration module for the In-Memory Python Console Todo Application.

This module contains application-level configuration settings.
"""


class Config:
    """Application configuration settings."""

    # Maximum length for todo titles
    MAX_TODO_TITLE_LENGTH = 500

    # Application name
    APP_NAME = "In-Memory Python Console Todo Application"

    # Version
    VERSION = "1.0.0"

    # Default console prompt
    PROMPT = ">>> "