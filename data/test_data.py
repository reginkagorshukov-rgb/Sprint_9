from dataclasses import dataclass
from pathlib import Path
from helpers.generators import generate_recipe_name
from data.models import User, Recipe


PROJECT_ROOT = Path(__file__).parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"

class TestData:
    DEFAULT_PASSWORD = "Test123456789!"

    VALID_USER = User(
        username="testuser_valid",
        email="testuser_valid@mail.ru",
        password=DEFAULT_PASSWORD,
        first_name="Test",
        last_name="Valid"
    )