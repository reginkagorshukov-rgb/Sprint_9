from dataclasses import dataclass
from data.test_data import TestData
import pytest
from pathlib import Path
ASSETS_DIR = Path(__file__).parent / "assets"

@dataclass
class Recipe:
    name: str
    description: str
    ingredients: list
    cooking_time: int
    tags: list

class TestRecipeData:
    
    @staticmethod
    def get_full_recipe():
        return Recipe(
            name=f"Тестовый рецепт {TestData.generate_random_string(4)}",
            description="Рецепт содержит все необходимые ингредиенты и шаги для вкусного приготовления.",
            ingredients=[
                {"name": "яйца перепелиные", "amount": "200"},
                {"name": "абрикосовое пюре", "amount": "300"},
                {"name": "яблоки антоновка", "amount": "250"}
            ],
            cooking_time=30,
            tags=["Завтрак", "Десерт"]
        )
    
    @staticmethod
    def get_minimal_recipe():
        return Recipe(
            name=f"Минимальный рецепт {TestData.generate_random_string(3)}",
            description="Минимальное описание рецепта",
            ingredients=[
                {"name": "Соль", "amount": "1"}
            ],
            cooking_time=5,
            tags=["Простой"]
        )
    
    @staticmethod
    def get_recipe_with_ingredient():
        return {
            "recipe_name": f"Рецепт с ингредиентом {TestData.generate_random_string(5)}",
            "recipe_description": "Рецепт, созданный с использованием ингредиента из выпадающего списка",
            "ingredient_name": "Сахар",
            "ingredient_amount": "150",
            "cooking_time": 45,
            "tags": ["Десерт", "Сладкое"]
        }
    
    @staticmethod
    def get_test_image_path():
        image_path = ASSETS_DIR / "test_image.jpg"
        return str(image_path.absolute())

@pytest.fixture
def full_recipe_data():
    return TestRecipeData.get_full_recipe()

@pytest.fixture
def minimal_recipe_data():
    return TestRecipeData.get_minimal_recipe()

@pytest.fixture
def recipe_with_ingredient_data():
    return TestRecipeData.get_recipe_with_ingredient()

