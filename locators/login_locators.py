from selenium.webdriver.common.by import By

class Login:
    USERNAME_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    LOGIN_FORM = (By.CSS_SELECTOR, "form")
    LOGOUT_BUTTON = (By.XPATH, "//a[contains(text(), 'Выход')]")