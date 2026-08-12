import allure
from pages.login_page import LoginPage
from pages.recipe_page import RecipePage
from data.test_data_existing_users import ExistingUsers
from data.test_data_recipes import TestRecipeData
from data.test_data_recipes import full_recipe_data, minimal_recipe_data, recipe_with_ingredient_data
from urls import Urls
from locators.recipe_locators import RecipeLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

@allure.feature("Создание рецепта")
class TestCreateRecipe:

    @allure.story("Авторизоваться и перейти на таб «Создать рецепт»")
    def test_navigate_to_create_recipe(self, driver, existing_user):
        login_page = LoginPage(driver)
        recipe_page = RecipePage(driver)
        login_page.navigate_to(Urls.SIGNIN_PAGE)
        login_page.login_user(existing_user.email, existing_user.password)
        with allure.step("Проверка авторизация пользователя"):
            assert login_page.is_logout_button_present()
        login_page.navigate_to(Urls.CREATE_RECIPE_PAGE)
        login_page.wait_for_url_contains("create", timeout=10)
        with allure.step("Проверка перехода на страницу создания рецепта"):
            assert "create" in login_page.get_current_url().lower()
   
    @allure.story("Заполнить все поля формы создания рецепта и нажать кнопку «Создать рецепт»")
    def test_create_recipe_full_flow(self, driver, existing_user, full_recipe_data, image_path):
        login_page = LoginPage(driver)
        recipe_page = RecipePage(driver)
        login_page.navigate_to(Urls.SIGNIN_PAGE)
        login_page.login_user(existing_user.email, existing_user.password)
        login_page.is_logout_button_present()
        login_page.navigate_to(Urls.CREATE_RECIPE_PAGE)
        login_page.wait_for_url_contains("create", timeout=10)

        with allure.step("Заполнение формы создания рецепта"):
            recipe_page.fill_recipe_form(full_recipe_data, image_path)
        
        with allure.step("Создание рецепта"):
            recipe_page.submit_recipe()
            recipe_page.wait_for_url_contains("recipes", timeout=10)
        
        with allure.step("Проверка отображения карточки созданного рецепта"):
            recipe_page.is_recipe_card_present()
            assert "recipes" in recipe_page.get_current_url().lower()
        
        with allure.step("Проверка названия созданного рецепта"):
            assert "Тестовый рецепт" in recipe_page.get_recipe_title()