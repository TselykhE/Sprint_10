import allure
from pages.rendering_route_selection_block_page import RenderingRouteSelectionBlockPage
from pages.order_taxi_page import OrderTaxiPage
from pages.ordering_taxi_fare_page import OrderingTaxiFarePage
from data import Data
from pages.rendering_route_page import RenderingRoutePage
from conftests import *


class TestOrderTaxi:

    @allure.title('Проверка появления окна ожидания машины и его элементов')
    def test_order_taxi_waiting_window(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        rrsb.click_order_taxi_button()
        otf = OrderingTaxiFarePage(driver)
        otf.click_on_order_requirements()
        otf.click_on_checkbox_table_for_notebook()
        otf.click_on_checkbox_table_for_notebook()
        ot = OrderTaxiPage(driver)
        ot.click_enter_number_and_order_button()
        title, time_counter, button_cancel, button_details = ot.get_items_from_taxi_waiting_page()
        assert title == Data.CHECK_TITLE_WAITING_ORDER_TAXI and time_counter == True and button_cancel == True and button_details == True

    @allure.title('Проверка отображения окна совершенного заказа и его элементов')
    def test_displaying_complete_order_window(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        rrsb.click_order_taxi_button()
        ot = OrderTaxiPage(driver)
        ot.click_enter_number_and_order_button()
        ot.waiting_timer()
        title, car_number, car_picture, driver_picture, rating, driver_name, button_close, button_details = ot.get_items_from_assigned_taxi()
        assert Data.CHECK_TITLE_COMPLETE_ORDER_TAXI in title and car_number == True and car_picture == True and driver_picture == True and rating == Data.CHECK_RATING and driver_name == True and button_close == True and button_details == True

    @allure.title('Проверка если нажать кнопку Детали в блоке "Ещё про поездку" - указана стоимость, которая была при выборе тарифа')
    def test_more_about_trip_details_same_price(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        rrsb.click_order_taxi_button()
        ot = OrderTaxiPage(driver)
        otf = OrderingTaxiFarePage(driver)
        fare_price = otf.get_price_fare_work()
        ot.click_enter_number_and_order_button()
        ot.waiting_timer()
        ot.click_details()
        fare_price_order_complete = ot.get_price_from_page_details()
        assert fare_price == fare_price_order_complete

    @allure.title('Проверка если нажать кнопку "Отмена" - Окно закрывается')
    @pytest.mark.xfail(reason="Баг: кнопка 'Отменить' в окошке Заказа такси не работает")
    def test_cancel_button_close_window(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        rrsb.click_order_taxi_button()
        ot = OrderTaxiPage(driver)
        ot.click_enter_number_and_order_button()
        ot.waiting_timer()
        ot.click_cancel()
        assert not ot.search_cancel_button() == True
