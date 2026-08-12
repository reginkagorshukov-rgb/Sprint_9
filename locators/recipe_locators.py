from selenium.webdriver.common.by import By

class RecipeLocators:
    
    RECIPE_NAME_INPUT = (By.CSS_SELECTOR, ".styles_inputField__3eqTj")
    RECIPE_DESCRIPTION_INPUT = (By.CSS_SELECTOR, ".styles_textareaField__1wfhC")
    RECIPE_COOKING_TIME_INPUT = (By.XPATH, "//div[contains(@class, 'styles_ingredientsTimeInput__3oqdd')]//input")
    INGREDIENT_SEARCH_INPUT = (By.XPATH, "//input[contains(@placeholder, 'Ингредиент')] | //input[contains(@class, 'ingredient')]")
    INGREDIENT_AMOUNT_INPUT = (By.XPATH, "//input[contains(@class, 'ingredientsAmountValue')]")
    ADD_INGREDIENT_BUTTON = (By.XPATH, "//*[self::button or self::div][normalize-space()='Добавить ингредиент']")
    INGREDIENT_OPTIONS = (By.CSS_SELECTOR, ".styles_container__3ukwm")
    ADDED_INGREDIENT =  (By.XPATH, "//*[contains(normalize-space(), '{ingredient}') and contains(normalize-space(), '{amount}')]")
    IMAGE_INPUT = (By.CSS_SELECTOR, "input.styles_fileInput__3HjP3")
    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Создать рецепт']")
    RECIPE_CARD = (By.XPATH, "//*[contains(@class, 'card') or contains(@class, 'recipe')][.//*[normalize-space()='{name}'] or contains(., '{name}')]")
    RECIPE_TITLE = (By.CSS_SELECTOR, ".styles_single-card__title__2QMPq")