from pages.base_page import BasePage
from locators.registration_locators import Registration
import allure
import time

class RegistrationPage(BasePage):

    @allure.step("Клик по кнопке 'Создать аккаунт'")
    def click_create_account(self):
        self.click_element(Registration.CREATE_ACCOUNT_BUTTON)
    
    @allure.step("Заполнение формы регистрации")
    def fill_registration_form(self, user):
        self.send_keys_to_element(Registration.USERNAME_INPUT, user.username)
        self.send_keys_to_element(Registration.EMAIL_INPUT, user.email)
        self.send_keys_to_element(Registration.PASSWORD_INPUT, user.password)
        self.send_keys_to_element(Registration.FIRST_NAME_INPUT, user.first_name)
        self.send_keys_to_element(Registration.LAST_NAME_INPUT, user.last_name)
    
    @allure.step("Отправка формы регистрации")
    def submit_registration(self):
        self.click_element(Registration.SUBMIT_BUTTON)
    
    @allure.step("Клик по ссылке 'Войти'")
    def click_login_link(self):
        self.click_element(Registration.LOGIN_LINK)
    
    @allure.step("Проверка наличия формы регистрации")
    def is_registration_form_present(self):
        return self.is_element_present(Registration.USERNAME_INPUT) or \
               self.is_element_present(Registration.EMAIL_INPUT)
    
    @allure.step("Полная регистрация пользователя")
    def register_user(self, user):
        self.fill_registration_form(user)
        self.submit_registration()
        self.wait_for_url_contains("signin", timeout=10)