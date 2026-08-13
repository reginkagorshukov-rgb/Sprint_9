import allure
from pages.registration_page import RegistrationPage
from pages.login_page import LoginPage
from urls import Urls
from helpers.generators import generate_valid_user

@allure.feature("Создание аккаунта")
class TestRegistration:
    @allure.title("Нажатие на кнопку «Создать аккаунт»")
    def test_navigate_to_registration_from_main(self, driver):
        reg = RegistrationPage(driver)
        reg.navigate_to(reg.base_url)
        reg.click_create_account()
        with allure.step("Проверка URL страницы после нажатия на кнопку «Создать аккаунт»"):
            assert "signup" in reg.get_current_url().lower()

    @allure.title("Заполнение всех полей формы регистрации и нажатие кнопки «Создать аккаунт»")
    def test_registration(self, driver):
        
        valid_user = generate_valid_user()
        registration_page = RegistrationPage(driver)
        registration_page.navigate_to(Urls.SIGNUP_PAGE)
        registration_page.register_user(valid_user)
        with allure.step("Проверка перехода на страницу авторизации"):
            assert "signin" in registration_page.get_current_url().lower()

        login_page = LoginPage(driver)
        with allure.step("Проверка отображения формы авторизации"):
            assert login_page.is_login_form_present()