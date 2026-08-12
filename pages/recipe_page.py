from pages.base_page import BasePage
from locators.recipe_locators import RecipeLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
import allure

class RecipePage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        self.IMAGE_INPUT = RecipeLocators.IMAGE_INPUT
    
    @allure.step("Проверка наличия формы создания рецепта")
    def is_create_recipe_form_present(self):
        return (self.is_element_present(RecipeLocators.RECIPE_NAME_INPUT) and
                self.is_element_present(RecipeLocators.RECIPE_DESCRIPTION_INPUT) and
                self.is_element_present(RecipeLocators.INGREDIENT_SEARCH_INPUT) and
                self.is_element_present(RecipeLocators.RECIPE_COOKING_TIME_INPUT) and
                self.is_element_present(RecipeLocators.SUBMIT_BUTTON))
    
    @allure.step("Заполнение формы создания рецепта")
    def fill_recipe_form(self, recipe_data, image_path):
        self.send_keys_to_element(RecipeLocators.RECIPE_NAME_INPUT, recipe_data.name)
        self.send_keys_to_element(RecipeLocators.RECIPE_DESCRIPTION_INPUT, recipe_data.description)
        self.send_keys_to_element(RecipeLocators.RECIPE_COOKING_TIME_INPUT, str(recipe_data.cooking_time))
        
        for ingredient in recipe_data.ingredients:
            ingredient_name = ingredient.get("name", "")
            ingredient_amount = ingredient.get("amount", "")
            self.search_and_select_ingredient(ingredient_name, ingredient_amount)
        self.upload_image(image_path)
        

    
    @allure.step("Поиск и выбор ингредиента из списка")
    def search_and_select_ingredient(self, ingredient_name, amount):
        try:
  
            ingredient_search = self.wait.until(
                EC.visibility_of_element_located(RecipeLocators.INGREDIENT_SEARCH_INPUT)
            )
            ingredient_search.clear()
            ingredient_search.send_keys(ingredient_name)
            
   
            options = self.wait.until(
                EC.presence_of_all_elements_located(RecipeLocators.INGREDIENT_OPTIONS)
            )
            

            selected = False
            for option in options:
                if option.is_displayed() and ingredient_name.lower() in option.text.lower():
                    option.click()
                    selected = True
                    break
            
            if not selected and options:
                for option in options:
                    if option.is_displayed() and option.text.strip():
                        option.click()
                        selected = True
                        break
            
            if not selected:
                raise Exception(f"Не найден вариант для ингредиента '{ingredient_name}'")
            

            amount_input = self.wait.until(
                EC.visibility_of_element_located(RecipeLocators.INGREDIENT_AMOUNT_INPUT)
            )
            amount_input.clear()
            amount_input.send_keys(str(amount))
            

            add_button = self.wait.until(
                EC.element_to_be_clickable(RecipeLocators.ADD_INGREDIENT_BUTTON)
            )
            add_button.click()
            

            self.wait.until(
                EC.presence_of_element_located(RecipeLocators.ADD_INGREDIENT_BUTTON)
            )
            
        except Exception as e:
            self.driver.save_screenshot(f"error_ingredient_{ingredient_name}.png")
            raise
            
    def upload_image(self, image_path):
        element = self.wait.until(EC.presence_of_element_located(self.IMAGE_INPUT))
        element.send_keys(image_path)        
    
    @allure.step("Нажатие кнопки 'Создать рецепт'")
    def submit_recipe(self):
        submit_button = self.wait.until(
            EC.element_to_be_clickable(RecipeLocators.SUBMIT_BUTTON)
        )
        submit_button.click()
    
    @allure.step("Проверка наличия карточки рецепта")
    def is_recipe_card_present(self):
        try:
            self.wait.until(EC.presence_of_element_located(RecipeLocators.RECIPE_CARD))
            return True
        except TimeoutException:
            return False
    
    @allure.step("Получение названия рецепта из карточки")
    def get_recipe_title(self):
        try:
            title_element = self.wait.until(
                EC.visibility_of_element_located(RecipeLocators.RECIPE_TITLE)
            )
            return title_element.text
        except TimeoutException:
            return ""
    
