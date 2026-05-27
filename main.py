from core.system import System
from models.user import User
from models.admin import Admin

def main() -> None:

    sys = System()

    user1 = User("sebastian_qa", "securePass123")
    admin1 = Admin("root_admin", "admin2026", ["delete_user", "view_logs"])

    print("--- Testing User Registration ---")
    print(f"Registering standard user: {sys.register_user(user1)}")  # Expected: True
    print(f"Registering admin user: {sys.register_user(admin1)}")    # Expected: True
    print(f"Registering duplicate user: {sys.register_user(user1)}") # Expected: False

    print("\n--- Testing Authentication (Login) ---")
    print(f"Login successful: {sys.login('sebastian_qa', 'securePass123')}")  # Expected: True
    print(f"Login failed (wrong pass): {sys.login('sebastian_qa', 'wrong')}") # Expected: False
    print(f"Login failed (non-existent): {sys.login('ghost', '123')}")        # Expected: False

    print("\n--- Testing Authorization (Permissions) ---")
    # A standard user shouldn't have admin access
    print(f"Standard user admin check: {sys.check_admin_access('sebastian_qa', 'delete_user')}") # Expected: False
    # Admin with correct permission
    print(f"Admin correct permission: {sys.check_admin_access('root_admin', 'delete_user')}")   # Expected: True
    # Admin with missing permission
    print(f"Admin missing permission: {sys.check_admin_access('root_admin', 'edit_code')}")    # Expected: False


if __name__ == "__main__":
    main()