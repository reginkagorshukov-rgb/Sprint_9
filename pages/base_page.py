from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from urls import Urls
import allure

class BasePage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.base_url = Urls.URL
    
    @allure.step("Клик по элементу")
    def click_element(self, locator):    
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    @allure.step("Ввод текста в элемент")
    def send_keys_to_element(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)
    
    @allure.step("Проверка наличия элемента")
    def is_element_present(self, locator, timeout=5):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    @allure.step("Ожидание URL содержит текст")
    def wait_for_url_contains(self, text, timeout=10):
        self.wait.until(EC.url_contains(text))
    
    @allure.step("Переход на страницу")
    def navigate_to(self, url):
        self.driver.get(url)
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
    
    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Поиск всех элементов по локатору")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Ожидание появления хотя бы одного элемента")
    def wait_for_any_element(self, locators_list, timeout=10):        
        for locator in locators_list:
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located(locator))
                return element
            except:
                continue
        raise Exception(f"Ни один из локаторов не найден: {locators_list}")