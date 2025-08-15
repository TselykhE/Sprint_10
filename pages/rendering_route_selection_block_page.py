import allure
from locators.rendering_route_selection_block_page_locators import RenderingRouteSelectionBlockPageLocators
from pages.base_page import BasePage

class RenderingRouteSelectionBlockPage(BasePage):

    @allure.step('Найти блок маршрута')
    def find_block_route(self):
        return self.find_element_and_wait(RenderingRouteSelectionBlockPageLocators.BLOCK_ROUTE)

    @allure.step('Получить цену')
    def route_result_price(self):
        return self.get_text_from_element(RenderingRouteSelectionBlockPageLocators.PRICE)

    @allure.step('Получить время в пути')
    def route_result_duration(self):
        return self.get_text_from_element(RenderingRouteSelectionBlockPageLocators.DURATION)

    @allure.step('Получить активный таб видов маршрута')
    def get_active_mode_tab(self):
        return self.get_text_from_element(RenderingRouteSelectionBlockPageLocators.MODE_ACTIVE)

    @allure.step('Кликнуть на таб Оптимальный')
    def click_optimal_mode_tab(self):
        self.click_on_element(RenderingRouteSelectionBlockPageLocators.OPTIMAL_MODE)

    @allure.step('Кликнуть на таб Свой')
    def click_svoy_mode_tab(self):
        self.click_on_element(RenderingRouteSelectionBlockPageLocators.SVOY_MODE)

    @allure.step('Кликнуть на таб Быстрый')
    def click_fast_mode_tab(self):
        self.click_on_element(RenderingRouteSelectionBlockPageLocators.FAST_MODE)

    @allure.step('Найти типы передвижения')
    def find_types(self):
        return self.find_elements(RenderingRouteSelectionBlockPageLocators.TYPES_DISABLED)

    @allure.step('Кликнуть на кнопку Вызвать такси')
    def click_order_taxi_button(self):
        self.click_on_element(RenderingRouteSelectionBlockPageLocators.ORDER_TAXI_BUTTON)

    @allure.step('Проверка видимости кнопки Вызвать такси')
    def check_visibility_button_order_taxi(self):
        return self.find_element_and_wait(RenderingRouteSelectionBlockPageLocators.ORDER_TAXI_BUTTON).is_displayed()

    @allure.step('Проверка видимости кнопки Забронировать')
    def check_visibility_button_book_taxi(self):
        return self.find_element_and_wait(RenderingRouteSelectionBlockPageLocators.BOOK_TAXI_BUTTON).is_displayed()

    @allure.step('Кликнуть на тариф Свой режим Драйв')
    def click_svoy_mode_drive_type(self):
        self.click_on_element(RenderingRouteSelectionBlockPageLocators.SVOY_MODE_TYPE_DRIVE)
