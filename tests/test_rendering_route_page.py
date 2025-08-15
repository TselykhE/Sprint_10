import allure
from pages.rendering_route_page import RenderingRoutePage
from data import Data
from conftests import *

class TestRenderingRoutePage:

    @allure.title('При вводе двух разных предустановленных адресов в поля "Откуда" и "Куда" на карте отображаются две точки начала и конца маршрута')
    def test_rendering_route(self,driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rr.enter_field_from(Data.ADDRESS1)
        rr.enter_field_to(Data.ADDRESS2)
        a_b = rr.find_a_b_route()
        assert a_b[0].text == Data.CHECK_FIRST_ADDRESS and a_b[1].text == Data.ADDRESS2
