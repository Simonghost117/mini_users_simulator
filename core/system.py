from models.user import User
from models.admin import Admin

class System:
    """Core system class that manages user registration and authentication."""

    def __init__(self) -> None:
        """Initialize the system with an empty registry of users."""
        self._users_registry: dict[str, User] = {}

    def register_user(self, user: User) -> bool:
        """
        Add a user to the registry. 
        Validation: If the username already exists, do not add it and return False.
        If it doesn't exist, add it and return True.
        """
        username = user.username

        if user.username not in self._users_registry :
            self._users_registry[username] = user
            return True

        return False

 
    def login(self, username: str, password: str) -> bool:
        """
        Authenticate a user.
        1. Check if the username exists in the registry.
        2. If it exists, use the user's validation method to check the password.
        3. Return True only if both conditions are met.
        """        
        user_registered = self._users_registry.get(username)        
        if user_registered:
            return user_registered.validate_password(password)
        
        return False

    def check_admin_access(self, username: str, required_permission: str) -> bool:
        """
        1. Find the user in the registry.
        2. Check if the user is an instance of 'Administrador' (Use isinstance() function).
        3. If it is an admin, check if they have the required_permission.
        4. Return False if the user is standard or doesn't have the permission.
        """
        user_admin = self._users_registry.get(username)

        if not isinstance(user_admin, Admin):
            return False
        
        return user_admin.has_permission(required_permission)
            