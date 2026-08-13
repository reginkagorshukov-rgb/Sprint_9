from dataclasses import dataclass

@dataclass
class ExistingUser:
    email: str
    password: str
    username: str = None
    first_name: str = None
    last_name: str = None

class ExistingUsers:
    
    DEFAULT_USER = ExistingUser(
        email="reginkagorsh",
        password="89272785705q",
        username="testuser",
        first_name="Test",
        last_name="User"
    )
    
    @staticmethod
    def get_default_user():
        return ExistingUsers.DEFAULT_USER
