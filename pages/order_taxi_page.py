import allure
from locators.order_taxi_locators import OrderTaxiPageLocators
from pages.base_page import BasePage

class OrderTaxiPage(BasePage):

    @allure.step('Клик на кнопку "Ввести номер и заказать"')
    def click_enter_number_and_order_button(self):
        self.click_on_element(OrderTaxiPageLocators.ENTER_NUMBER_ORDER_BUTTON)

    @allure.step('Получить элементы со страницы ожидания такси')
    def get_items_from_taxi_waiting_page(self):
        title = self.get_text_from_element(OrderTaxiPageLocators.ORDER_HEADER_TITLE)
        time_counter = self.find_element_and_wait(OrderTaxiPageLocators.ORDER_HEADER_TIME).is_displayed()
        button_cancel = self.find_element_and_wait(OrderTaxiPageLocators.CANCEL_BUTTON).is_displayed()
        button_details = self.find_element_and_wait(OrderTaxiPageLocators.DETAILS_BUTTON).is_displayed()
        return title, time_counter, button_cancel, button_details

    @allure.step('Ожидание окончания таймера')
    def waiting_timer(self):
       self.waiting_element(OrderTaxiPageLocators.CAR_NUMBER)

    @allure.step('Получить элементы с окна назначенного такси')
    def get_items_from_assigned_taxi(self):
        title = self.get_text_from_element(OrderTaxiPageLocators.ORDER_HEADER_TITLE)
        car_number  = self.find_element_and_wait(OrderTaxiPageLocators.CAR_NUMBER).is_displayed()
        car_picture = self.find_element_and_wait(OrderTaxiPageLocators.CAR_PICTURE).is_displayed()
        driver_picture = self.find_element_and_wait(OrderTaxiPageLocators.DRIVER_PICTURE).is_displayed()
        rating = self.get_text_from_element(OrderTaxiPageLocators.RATING)
        driver_name = self.find_element_and_wait(OrderTaxiPageLocators.DRIVER_NAME).is_displayed()
        button_cancel = self.find_element_and_wait(OrderTaxiPageLocators.CANCEL_BUTTON).is_displayed()
        button_details = self.find_element_and_wait(OrderTaxiPageLocators.DETAILS_BUTTON).is_displayed()
        return title, car_number, car_picture, driver_picture, rating, driver_name, button_cancel, button_details

    @allure.step('Получить цену из "Деталей"')
    def get_price_from_page_details(self):
        text = self.get_text_from_element(OrderTaxiPageLocators.DETAILS_PRICE)
        price = self.extract_numbers_with_regex(text)
        return price

    @allure.step('Клик на кнопку "Детали"')
    def click_details(self):
        self.click_on_element(OrderTaxiPageLocators.DETAILS_BUTTON)

    @allure.step('Клик на кнопку "Отменить"')
    def click_cancel(self):
        self.click_on_element(OrderTaxiPageLocators.CANCEL_BUTTON)

    @allure.step('Поиск кнопки "Отменить"')
    def search_cancel_button(self):
        return self.find_element_and_wait(OrderTaxiPageLocators.CANCEL_BUTTON).is_displayed()
