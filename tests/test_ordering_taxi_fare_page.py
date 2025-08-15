import allure
from pages.ordering_taxi_fare_page import OrderingTaxiFarePage
from pages.rendering_route_selection_block_page import RenderingRouteSelectionBlockPage
from pages.rendering_route_page import RenderingRoutePage
from data import Data
from conftests import *

class TestOrderingTaxiFarePage:

    @allure.title('Проверка при вызове такси открывается форма заказа со всеми 6 тарифами по ТЗ, один из них активный')
    def test_open_fare_form(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        rrsb.click_order_taxi_button()
        otf = OrderingTaxiFarePage(driver)
        active_fare = otf.get_active_fare()
        fares_name_on_page = otf.get_fares_name()
        assert fares_name_on_page == Data.FARE_NAME and active_fare.get_attribute('class') == 'tcard active'

    @allure.title('Проверка при наведении на иконку i в правом верхнем углу каждого тарифа отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ')
    def test_i_fare_options(self, driver):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        rrsb.click_order_taxi_button()
        otf = OrderingTaxiFarePage(driver)
        result = otf.check_display_fare_options()
        assert result == True

    @allure.title('Проверка под тарифами отображается блок с полями Телефон, Способ оплаты, Комментарий водителю, Требования к заказу Заказ тарифа Такси')
    @pytest.mark.xfail(reason = "Баг: описания тарифов Сонный и Разговорчивый перепутаны")
    @pytest.mark.parametrize(
        "fare_name, fare_description",
        [
            ('Рабочий', 'Для деловых особ, которых отвлекают'),
            ('Сонный', 'Для тех, кто не выспался'),
            ('Отпускной', 'Если пришла пора отдохнуть'),
            ('Разговорчивый', 'Если мысли не выходят из головы'),
            ('Утешительный', 'Если хочется свернуться калачиком'),
            ('Глянцевый', 'Если нужно блистать')
        ]
    )
    def test_fare_details(self, driver, fare_name, fare_description):
        rr = RenderingRoutePage(driver)
        rr.enter_route(Data.ADDRESS1, Data.ADDRESS2)
        rrsb = RenderingRouteSelectionBlockPage(driver)
        rrsb.click_order_taxi_button()
        otf = OrderingTaxiFarePage(driver)
        otf.switching_fares(fare_name)
        otf.move_to_fare_info()
        fare_name_active, fare_name_info, fare_description_info = otf.get_name_active_fare_and_info()
        assert fare_name_active == fare_name and fare_name_info == fare_name and fare_description_info == fare_description
