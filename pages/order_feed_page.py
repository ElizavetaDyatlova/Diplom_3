import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.order_feed_locators import OrderFeedLocators

class OrderFeedPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Получение значения счётчика 'Выполнено за всё время'")
    def get_total_orders(self):
        return self.driver.find_element(*OrderFeedLocators.TOTAL_ORDERS_COUNTER).text

    @allure.step("Получение значения счётчика 'Выполнено за сегодня'")
    def get_today_orders(self):
        return self.driver.find_element(*OrderFeedLocators.TODAY_ORDERS_COUNTER).text

    @allure.step("Получение номера заказа в разделе 'В работе'")
    def get_order_in_progress(self):
        return self.driver.find_element(*OrderFeedLocators.ORDER_IN_PROGRESS).text