from dataclasses import dataclass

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