"""
Example: Simple Multi-File Task with Cursor.AI Agent

This demonstrates how an agent can work across multiple files
to create a complete feature.
"""

# File 1: models/user.py
# Agent creates this file with user model

class User:
    """User model for authentication."""
    
    def __init__(self, username: str, email: str):
        self.username = username
        self.email = email
        self.created_at = None
    
    def to_dict(self):
        """Convert user to dictionary."""
        return {
            "username": self.username,
            "email": self.email,
            "created_at": self.created_at
        }

# File 2: routes/users.py
# Agent creates this file with user routes

from models.user import User

def create_user(username: str, email: str):
    """Create a new user."""
    user = User(username, email)
    # Save to database (simplified)
    return user

def get_user(username: str):
    """Get user by username."""
    # Retrieve from database (simplified)
    return None

# File 3: tests/test_users.py
# Agent creates this file with tests

import pytest
from models.user import User
from routes.users import create_user

def test_user_creation():
    """Test user creation."""
    user = create_user("testuser", "test@example.com")
    assert user.username == "testuser"
    assert user.email == "test@example.com"

def test_user_to_dict():
    """Test user serialization."""
    user = User("testuser", "test@example.com")
    user_dict = user.to_dict()
    assert user_dict["username"] == "testuser"

"""
Agent Task: "Create a user management system with model, routes, and tests"

The agent:
1. Creates models/user.py with User class
2. Creates routes/users.py with user routes
3. Creates tests/test_users.py with tests
4. Maintains consistency across files
5. Follows existing patterns
"""

