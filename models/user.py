class User:
    """Class representing a standard system user."""

    def __init__(self, username: str, password: str) -> None:
        """
        Initialize a new user.
        Attributes must be encapsulated (protected) using a single underscore.
        """
        self._username: str = username
        self._password: str = password  # In a real app, this would be hashed.

    @property
    def username(self) -> str:
        """Getter for the username."""
        return self._username

    def validate_password(self, password_to_check: str) -> bool:
        """
        COMPLETAR POR EL ESTUDIANTE.
        Compare the provided password with the encapsulated password.
        Return True if they match, False otherwise.
        """
        return self._password == password_to_check
