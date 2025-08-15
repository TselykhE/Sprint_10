import allure
from locators.rendering_route_page_locators import RenderingRoutePageLocators
from data import Urls
from pages.base_page import BasePage

class RenderingRoutePage(BasePage):

    @allure.step('Заполнить поле Откуда')
    def enter_field_from(self, address):
        self.enter_text(RenderingRoutePageLocators.FROM, address)

    @allure.step('Заполнить поле Куда')
    def enter_field_to(self, address):
        self.enter_text(RenderingRoutePageLocators.TO, address)

    @allure.step('Найти начальную и конечную точку маршрута')
    def find_a_b_route(self):
        self.find_element_and_wait(RenderingRoutePageLocators.A_B)
        return self.find_elements(RenderingRoutePageLocators.A_B)

    def enter_route(self, first_address, second_address):
        self.go_to_url(Urls.URL)
        self.enter_field_from(first_address)
        self.enter_field_to(second_address)
        self.find_a_b_route()
