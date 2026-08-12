from selenium.webdriver.common.by import By

class Registration:
    CREATE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "a.style_link__1kPh8.styles_menuButton__1RUEF")
    USERNAME_INPUT = (By.NAME, "username")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    FIRST_NAME_INPUT = (By.NAME, "first_name")
    LAST_NAME_INPUT = (By.NAME, "last_name")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button.style_button__1FFWl.styles_button__146Sy.style_button_style_dark-blue__1cpq7")    
    LOGIN_LINK = (By.XPATH, "//a[contains(text(), 'Войти') or contains(@href, 'signin')]")
    REGISTER_LINK = (By.XPATH, "//a[contains(text(), 'Создать аккаунт') or contains(@href, 'signup')]")
        