from models.user import User

class Admin(User):
    """Class representing an administrative user with elevated privileges."""

    def __init__(self, username: str, password: str, permissions: list[str]) -> None:
        """
        COMPLETAR POR EL ESTUDIANTE.
        Initialize an Admin user. Use super() to initialize username and password.
        Then, assign the permissions list to a protected attribute.
        """
        super().__init__(username, password) # Cuando se hace un super(Herencia) el asume el self, por lo tanto solo se pasan los argumentos del padre
        self._permissions: list = permissions

    def has_permission(self, permission_name: str) -> bool:
        """
        COMPLETAR POR EL ESTUDIANTE.
        Check if the admin has a specific permission in their list.
        """
        if permission_name in self._permissions:
            return True
         
        return False