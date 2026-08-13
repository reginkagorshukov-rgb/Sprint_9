import allure
from urls import Urls

@allure.feature("Авторизация пользователя")
class TestLogin:

    @allure.title("Нажатие на кнопку «Войти»")
    def test_login_from_main_page(self, driver, login_page, registration_page, existing_user):
        login_page.navigate_to(Urls.RECIPERS_PAGE)
        registration_page.click_login_link()
        with allure.step("Проверка URL страницы после нажатия на кнопку «Войти»"):     
            login_page.wait_for_url_contains("signin", timeout=5)
            assert "signin" in registration_page.get_current_url().lower()

    @allure.title("Заполнить все поля формы авторизации и нажать кнопку «Войти»")
    def test_login(self, driver, login_page, registration_page, existing_user):
        login_page.navigate_to(Urls.HOME_PAGE)
        login_page.fill_login_form(existing_user.email, existing_user.password)
        login_page.submit_login()
        login_page.wait_for_url_contains("recipes", timeout=10)
        with allure.step("Проверка перехода на главную страницу"):
            assert "recipes" in login_page.get_current_url()
        with allure.step("Проверка отображения ли кнопки «Выход»"):
            assert login_page.is_logout_button_present()