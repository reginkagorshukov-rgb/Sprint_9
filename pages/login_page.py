from pages.base_page import BasePage
from locators.login_locators import Login
import allure

class LoginPage(BasePage):
    
    @allure.step("Проверка наличия формы авторизации")
    def is_login_form_present(self) -> bool:
        has_username = self.is_element_present(Login.USERNAME_INPUT)
        has_password = self.is_element_present(Login.PASSWORD_INPUT)
        return has_username and has_password

    @allure.step("Заполнение формы авторизации")
    def fill_login_form(self, email: str, password: str) -> None:
        self.send_keys_to_element(Login.USERNAME_INPUT, email)
        self.send_keys_to_element(Login.PASSWORD_INPUT, password)
    
    @allure.step("Нажатие кнопки 'Войти'")
    def submit_login(self) -> None:
        self.click_element(Login.SUBMIT_BUTTON)

    @allure.step("Полная авторизация пользователя")
    def login_user(self, email: str, password: str) -> None:
        self.fill_login_form(email, password)
        self.submit_login()
        self.wait_for_url_contains("/", timeout=10)

    @allure.step("Проверка наличия кнопки 'Выход'")
    def is_logout_button_present(self) -> bool:
        return self.is_element_present(Login.LOGOUT_BUTTON)