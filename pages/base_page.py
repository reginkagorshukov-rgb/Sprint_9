from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from urls import Urls
import allure
from typing import List, Tuple, Any
from selenium.webdriver.remote.webelement import WebElement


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

    @allure.step("Получение атрибута элемента")
    def get_element_attribute(self, locator, attribute_name):
        element = self.wait.until(EC.presence_of_element_located(locator))
        return element.get_attribute(attribute_name)
    
    @allure.step("Получение текста элемента")
    def get_element_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text
    
    @allure.step("Сохранение скриншота")
    def save_screenshot(self, filename):
        self.driver.save_screenshot(filename)

    @allure.step("Ожидание видимости элемента")
    def wait_for_element_visible(self, locator: Tuple[Any, str], timeout: int = 10) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    @allure.step("Ожидание кликабельности элемента")
    def wait_for_element_clickable(self, locator: Tuple[Any, str], timeout: int = 10) -> WebElement:
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    @allure.step("Ожидание наличия всех элементов")
    def wait_for_elements_present(self, locator: Tuple[Any, str], timeout: int = 10) -> List[WebElement]:
        return self.wait.until(EC.presence_of_all_elements_located(locator)) 

    @allure.step("Ожидание присутствия элемента в DOM")
    def wait_for_element_present(self, locator: Tuple[Any, str], timeout: int = 10) -> WebElement:
        return self.wait.until(EC.presence_of_element_located(locator))    