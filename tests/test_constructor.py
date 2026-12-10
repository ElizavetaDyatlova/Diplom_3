from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators

class TestConstructor:
    def test_constructor_transition(self, driver):
        main_page = MainPage(driver)
        driver.get("https://stellarburgers.education-services.ru/")
        main_page.click_constructor()
        assert driver.find_element(*MainPageLocators.CONSTRUCTOR_TITLE).is_displayed()

    def test_order_feed_transition(self, driver):
        main_page = MainPage(driver)
        driver.get("https://stellarburgers.education-services.ru/")
        main_page.click_order_feed()
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element((By.XPATH, "//h1[contains(text(), 'Лента заказов')]"), "Лента заказов")
        )

    def test_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        driver.get("https://stellarburgers.education-services.ru/")
        main_page.click_ingredient()
        main_page.wait_for_modal()
        assert "Детали ингредиента" in driver.page_source
        main_page.close_modal()
        main_page.wait.until(EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY))

    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Используем перетаскивание, чтобы добавить ингредиент в заказ
        main_page.add_ingredient_to_order()
        
        # Ждём, пока счётчик увеличится (станет больше 0)
        WebDriverWait(driver, 5).until(
            lambda d: main_page.get_ingredient_counter() != "" and int(main_page.get_ingredient_counter()) > 0
        )
        
        final_counter = main_page.get_ingredient_counter()
        assert int(final_counter) > 0