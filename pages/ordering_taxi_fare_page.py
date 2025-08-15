import allure
from locators.ordering_taxi_fare_page_locators import OrderingTaxiFarePageLocators
from pages.base_page import BasePage

class OrderingTaxiFarePage(BasePage):

    @allure.step('Найти все тарифы')
    def find_all_fares(self):
        self.find_element_and_wait(OrderingTaxiFarePageLocators.FARE_WORK)
        return self.find_elements(OrderingTaxiFarePageLocators.FARE)

    @allure.step('Получить названия тарифов')
    def get_fares_name(self):
        fares = self.find_all_fares()
        fares_name = []
        for fare in fares:
            fares_name.append(fare.text)
        return fares_name

    @allure.step('Проверка отображения всех тарифных опций')
    def check_display_fare_options(self):
        fare_options = self.fare_options()
        all_displayed = all(element.is_displayed() for element in fare_options)
        return all_displayed

    @allure.step('Получить все тарифные опции')
    def fare_options(self):
        fare_options = [self.find_element_and_wait(OrderingTaxiFarePageLocators.PHONE),
                                       self.find_element_and_wait(OrderingTaxiFarePageLocators.PAYMENT_METHOD),
                                       self.find_element_and_wait(OrderingTaxiFarePageLocators.COMMENT),
                                       self.find_element_and_wait(OrderingTaxiFarePageLocators.REQUIREMENTS)]
        return fare_options

    @allure.step('Переключенить тариф')
    def switching_fares(self, fare_name):
        fares = self.find_elements(OrderingTaxiFarePageLocators.FARE)
        for fare in fares:
            if fare.text == fare_name:
                fare.click()

    @allure.step('Навести на иконку информации тарифа')
    def move_to_fare_info(self):
        self.move_to_element(OrderingTaxiFarePageLocators.FARE_INFO)

    @allure.step('Получить название активного тарифа и информации о тарифе')
    def get_name_active_fare_and_info(self):
        fare_name = self.get_text_from_element(OrderingTaxiFarePageLocators.TESTING_ACTIVE_FARE)
        fare_name_info = self.get_text_from_element(OrderingTaxiFarePageLocators.TESTING_HOVER_FARE_INFO)
        fare_description = self.get_text_from_element(OrderingTaxiFarePageLocators.TESTING_HOVER_FARE_DESCRIPTION)
        return fare_name, fare_name_info, fare_description

    @allure.step('Кликнуть на чекбокс "Столик для ноутбука"')
    def click_on_checkbox_table_for_notebook(self):
        self.click_on_element(OrderingTaxiFarePageLocators.CHECKBOX_TABLE_FOR_NOTEBOOK)

    @allure.step('Получить цены тарифа')
    def get_price_fare_work(self):
        text = self.get_text_from_element(OrderingTaxiFarePageLocators.FARE_WORK_PRICE)
        price = self.extract_numbers_with_regex(text)
        return price

    @allure.step('Получить активный тариф')
    def get_active_fare(self):
        return self.find_element_and_wait(OrderingTaxiFarePageLocators.FARE_WORK)

    @allure.step('Клик на "Требования к заказу"')
    def click_on_order_requirements(self):
        self.click_on_element(OrderingTaxiFarePageLocators.REQUIREMENTS)
