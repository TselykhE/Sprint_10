import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import re


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10
        self.wait = WebDriverWait(self.driver, self.timeout)

    @allure.step('Переход по урлу')
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step('Поиск элемента с ожиданием')
    def find_element_and_wait(self, locator):
        self.wait.until(ec.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step('Поиск элементов')
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step('Ожидание')
    def waiting_element(self, locator):
        WebDriverWait(self.driver, 55).until(ec.visibility_of_element_located(locator))

    @allure.step('Клик по элементу')
    def click_on_element(self, locator):
        self.wait.until(ec.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()

    @allure.step('Ввести текст')
    def enter_text(self, locator, text):
        self.find_element_and_wait(locator).send_keys(text)

    @allure.step('Получить текст элемента')
    def get_text_from_element(self, locator):
        return self.find_element_and_wait(locator).text

    @allure.step('Наведение на элемент')
    def move_to_element(self, locator):
        element = self.find_element_and_wait(locator)
        ActionChains(self.driver).move_to_element(element).perform()

    @allure.step('Развернуть окно')
    def maximize_window(self):
        self.driver.maximize_window()

    @allure.step('Получение номера')
    def extract_numbers_with_regex(self, text):
        return re.findall(r'\d+', text)
