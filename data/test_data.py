from dataclasses import dataclass
from pathlib import Path
import random
import string

PROJECT_ROOT = Path(__file__).parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"

@dataclass
class User:
    username: str
    email: str
    password: str
    first_name: str
    last_name: str

@dataclass
class Recipe:
    name: str
    description: str
    ingredients: list
    cooking_time: int
    tags: list

class TestData:
    
    @staticmethod
    def generate_random_string(length=8):
        letters = string.ascii_lowercase + string.digits
        return ''.join(random.choice(letters) for _ in range(length))
    
    @staticmethod
    def generate_unique_username():
        return f"testuser_{TestData.generate_random_string(8)}"
    
    @staticmethod
    def get_valid_user():
        username = TestData.generate_unique_username()
        return User(
            username=username,
            email=f"{username}@mail.ru",
            password="Test123456789!",
            first_name=f"Test_{TestData.generate_random_string(4)}",
            last_name=f"User_{TestData.generate_random_string(4)}"
        )