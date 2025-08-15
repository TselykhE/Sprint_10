import allure
from pages.rendering_route_page import RenderingRoutePage
from pages.rendering_route_selection_block_page import RenderingRouteSelectionBlockPage
from data import Data
from conftests import *

class TestRenderingRouteSelectionBlockPage:

    @allure.title('При вводе двух разных предустановленных адресов в поля "Откуда" и "Куда" под выбором адресов отображается блок с выбором маршрута')
    def test_route_selection_block_appear(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        class_name = rrsb.find_block_route()
        assert class_name.get_attribute('class') == 'type-picker shown'

    @allure.title('При вводе одинакового адреса в поля "Откуда" и "Куда" под выбором адресов отображается блок с выбором маршрута с текстом "Авто Бесплатно В пути 0 мин."')
    def test_same_from_to_text_and_duration(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS1)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        text = rrsb.route_result_price()
        duration = rrsb.route_result_duration()
        assert text == Data.CHECK_SAME_ADDRESS_TEXT and duration == Data.CHECK_SAME_ADDRESS_DURATION

    @allure.title('При переключении между видами маршрута (Оптимальный\Быстрый) происходит смена активного таба и пересчет времени и стоимости маршрута')
    def test_switch_tab(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        old_price = rrsb.route_result_price()
        rrsb.click_optimal_mode_tab()
        new_tab = rrsb.get_active_mode_tab()
        new_price = rrsb.route_result_price()
        assert new_tab == Data.NAME_OPTIMAL_TAB and old_price != new_price

    @allure.title('При переключении на вид маршрута Свой происходит смена активного таба и становятся активны типы передвижения (Машина, Пешком, Такси, Велосипед, Самокат, Драйв)')
    def test_mode_svoy(self,driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        rrsb.click_svoy_mode_tab()
        new_tab = rrsb.get_active_mode_tab()
        disabled_modes = rrsb.find_types()
        assert new_tab == Data.NAME_SVOY_TAB and len(disabled_modes) == 0

    @allure.title('При выборе вида маршрута Быстрый активна кнопка Вызвать такси')
    def test_fast_mode_visibility_order_taxi_button(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        block_route = RenderingRouteSelectionBlockPage(driver)
        block_route.click_svoy_mode_tab()
        block_route.click_fast_mode_tab()
        assert block_route.check_visibility_button_order_taxi() == True

    @allure.title('При выборе вида маршрута Свой, типа передвижения Драйв активна кнопка Забронировать')
    def test_svoy_mode_visibility_book_taxi_button(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        block_route = RenderingRouteSelectionBlockPage(driver)
        block_route.click_svoy_mode_tab()
        block_route.click_svoy_mode_drive_type()
        assert block_route.check_visibility_button_book_taxi() == True
