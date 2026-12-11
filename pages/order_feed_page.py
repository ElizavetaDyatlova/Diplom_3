import allure
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators

class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
    @allure.step("Получение значения счётчика 'Выполнено за всё время'")
    def get_total_orders(self):
        return int(self.get_text(OrderFeedLocators.TOTAL_ORDERS_COUNTER))

    @allure.step("Получение значения счётчика 'Выполнено за сегодня'")
    def get_today_orders(self):
        return int(self.get_text(OrderFeedLocators.TOTAL_ORDERS_COUNTER))

    @allure.step("Получение номера заказа в разделе 'В работе'")
    def get_order_in_progress(self):
        return self.get_text(OrderFeedLocators.ORDER_IN_PROGRESS)