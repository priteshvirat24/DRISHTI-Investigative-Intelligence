"""
DRISHTI Core Module

The shared kernel of the application. This module has ZERO external dependencies
beyond the Python standard library and pydantic-settings. Every other module
imports from core; core imports from nothing.

Contains:
- Configuration management
- Exception hierarchy
- Type definitions
- Enumerations
- Constants
- Structured logging setup
"""
