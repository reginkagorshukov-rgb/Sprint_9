import random
import string
from dataclasses import dataclass
from pathlib import Path
from data.models import User, Recipe

def generate_random_string(length=8):
    letters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(letters) for _ in range(length))


def generate_unique_username():
    return f"testuser_{generate_random_string(8)}"


def generate_unique_email():
    return f"{generate_unique_username()}@mail.ru"


def generate_valid_user():
    username = generate_unique_username()
    return User(
        username=username,
        email=f"{username}@mail.ru",
        password="Test123456789!",
        first_name=f"Test_{generate_random_string(4)}",
        last_name=f"User_{generate_random_string(4)}"
    )


def generate_recipe_name(prefix="Тестовый рецепт"):
    return f"{prefix} {generate_random_string(4)}"