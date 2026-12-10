from pages.order_feed_page import OrderFeedPage
from pages.main_page import MainPage
from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

class TestOrderFeed:
    def test_order_feed_counters(self, driver, test_user):
        driver.get("https://stellarburgers.education-services.ru/login")
        login_page = LoginPage(driver)
        login_page.login(test_user["email"], test_user["password"])
        
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )
        
        main_page = MainPage(driver)
        main_page.click_order_feed()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//h1[contains(text(), 'Лента заказов')]"))
        )
        
        order_feed = OrderFeedPage(driver)
        total_before = int(order_feed.get_total_orders())
        today_before = int(order_feed.get_today_orders())
        print(f"ДО: Всего = {total_before}, Сегодня = {today_before}")
        
        main_page.click_constructor()
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )
        
        main_page.create_order()
        print("Заказ создан и окно закрыто")
        
        main_page.click_order_feed()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//h1[contains(text(), 'Лента заказов')]"))
        )
        
        time.sleep(2)
        
        total_after = int(order_feed.get_total_orders())
        today_after = int(order_feed.get_today_orders())
        print(f"ПОСЛЕ: Всего = {total_after}, Сегодня = {today_after}")
        
        assert total_after > total_before, f"Счетчик 'Выполнено за все время' не увеличился: было {total_before}, стало {total_after}"
        assert today_after > today_before, f"Счетчик 'Выполнено за сегодня' не увеличился: было {today_before}, стало {today_after}"
        
        order_in_progress = order_feed.get_order_in_progress()
        print(f"Заказ в работе: {order_in_progress}")
        assert order_in_progress != ""