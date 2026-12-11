from pages.main_page import MainPage
from data.urls import UI_BASE_URL
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.common.by import By

class TestConstructor:
    def test_constructor_transition(self, driver):
        main_page = MainPage(driver)
        main_page.open(UI_BASE_URL)
        main_page.click_constructor()
        assert main_page.find_element(MainPageLocators.CONSTRUCTOR_TITLE).is_displayed()

    def test_order_feed_transition(self, driver):
        main_page = MainPage(driver)
        main_page.open(UI_BASE_URL)
        main_page.click_order_feed()
        assert main_page.find_element((By.XPATH, "//h1[contains(text(), 'Лента заказов')]")).is_displayed()

    def test_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open(UI_BASE_URL)
        main_page.click_ingredient()
        main_page.wait_for_modal()
        assert "Детали ингредиента" in main_page.driver.page_source
        main_page.close_modal()

    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        main_page.open(UI_BASE_URL)
        
        initial_counter = main_page.get_ingredient_counter()
        if initial_counter == "":
            initial_counter = "0"
        
        main_page.click_ingredient()
        main_page.add_ingredient_to_order()
        main_page.wait.until(lambda d: main_page.get_ingredient_counter() != initial_counter)

        final_counter = main_page.get_ingredient_counter()
        assert int(final_counter) > int(initial_counter)