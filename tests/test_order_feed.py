from pages.order_feed_page import OrderFeedPage
from pages.main_page import MainPage
from pages.login_page import LoginPage
from data.urls import UI_BASE_URL

class TestOrderFeed:
    def test_counters_increase_after_order(self, driver, test_user):
        login_page = LoginPage(driver)
        login_page.open(f"{UI_BASE_URL}/login")
        login_page.login(test_user["email"], test_user["password"])
        
        login_page.wait_for_url(f"{UI_BASE_URL}/")
        
        main_page = MainPage(driver)
        main_page.click_order_feed()
        
        order_feed = OrderFeedPage(driver)
        total_before = order_feed.get_total_orders()
        today_before = order_feed.get_today_orders()
        
        main_page.click_constructor()
        main_page.create_order()
        main_page.click_order_feed()
        
        order_feed.wait_until(lambda d: order_feed.get_total_orders() > total_before)
        
        assert order_feed.get_total_orders() > total_before
        assert order_feed.get_today_orders() > today_before

    def test_order_appears_in_progress(self, driver, test_user):
        login_page = LoginPage(driver)
        login_page.open(f"{UI_BASE_URL}/login")
        login_page.login(test_user["email"], test_user["password"])
        
        login_page.wait_for_url(f"{UI_BASE_URL}/")
        
        main_page = MainPage(driver)
        main_page.create_order()
        main_page.click_order_feed()
        
        order_feed = OrderFeedPage(driver)
        order_feed.wait_until(lambda d: order_feed.get_order_in_progress() != "")
        
        assert order_feed.get_order_in_progress() != ""