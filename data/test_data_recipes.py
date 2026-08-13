from dataclasses import dataclass
from pathlib import Path
from data.models import Recipe
from helpers.generators import generate_recipe_name


ASSETS_DIR = Path(__file__).parent / "assets"

@dataclass
class Recipe:
    name: str
    description: str
    ingredients: list
    cooking_time: int
    tags: list

class TestRecipeData:

    COMMON_INGREDIENTS = [
        {"name": "яйца перепелиные", "amount": "200"},
        {"name": "абрикосовое пюре", "amount": "300"},
        {"name": "яблоки антоновка", "amount": "250"}
    ]
    
    @staticmethod
    def get_full_recipe():
        return Recipe(
            name=generate_recipe_name("Тестовый рецепт"),
            description="Рецепт содержит все необходимые ингредиенты и шаги для вкусного приготовления.",
            ingredients=[
                TestRecipeData.COMMON_INGREDIENTS[0],
                TestRecipeData.COMMON_INGREDIENTS[1],
                TestRecipeData.COMMON_INGREDIENTS[2]
            ],
            cooking_time=30,
            tags=["Завтрак", "Обед"]
        )
    
    @staticmethod
    def get_test_image_path():
        image_path = ASSETS_DIR / "test_image.jpg"
        return str(image_path.absolute())