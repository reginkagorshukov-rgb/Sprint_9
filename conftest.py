import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from data.test_data_existing_users import ExistingUsers
from urls import Urls

@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture(scope="function")
def registration_page(driver):
    return RegistrationPage(driver)

@pytest.fixture(scope="function")
def existing_user():
    return ExistingUsers.get_default_user()

@pytest.fixture(scope="function")
def authenticated_driver(driver, existing_user):
    login_page = LoginPage(driver)
    login_page.navigate_to(Urls.SIGNIN_PAGE)
    login_page.login_user(existing_user.email, existing_user.password)
    assert login_page.is_logout_button_present()
    yield driver

@pytest.fixture(scope="function")
def authenticated_login_page(authenticated_driver):
    return LoginPage(authenticated_driver)

@pytest.fixture(scope="function")
def create_test_user(driver):
    from data.test_data import TestData
    from pages.registration_page import RegistrationPage
    from urls import Urls
    registration_page = RegistrationPage(driver)
    registration_page.navigate_to(Urls.SIGNUP_PAGE)
    new_user = TestData.get_valid_user()
    registration_page.register_user(new_user)
    assert "signin" in registration_page.get_current_url().lower()
    yield new_user


@pytest.fixture(scope="function")
def logout_button_selector():
    from locators.login_locators import Login
    return Login.LOGOUT_BUTTON

@pytest.fixture(scope="function")
def login_form_selector():
    from locators.login_locators import Login
    return Login.LOGIN_FORM

@pytest.fixture(scope="function")
def image_path():
    from data.test_data_recipes import TestRecipeData
    return TestRecipeData.get_test_image_path()