import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
    @allure.step("Клик по кнопке 'Конструктор'")
    def click_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Клик по кнопке 'Лента заказов'")
    def click_order_feed(self):
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Клик по ингредиенту")
    def click_ingredient(self):
        self.click_element(MainPageLocators.BUN_INGREDIENT)

    @allure.step("Ожидание появления всплывающего окна")
    def wait_for_modal(self):
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.INGREDIENT_DETAILS_TITLE))

    @allure.step("Закрытие всплывающего окна")
    def close_modal(self):
        self.click_element(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step("Получение значения счетчика ингредиента")
    def get_ingredient_counter(self):
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)

    @allure.step("Перетаскивание ингредиента в заказ")
    def add_ingredient_to_order(self):
        drop_zone = self.find_element(MainPageLocators.DROP_ZONE_TOP_BUN)
        ingredient = self.find_element(MainPageLocators.BUN_INGREDIENT)
        self.drag_and_drop_js(ingredient, drop_zone)

    @allure.step("Оформление заказа")
    def create_order(self):
        self.add_ingredient_to_order()
        self.click_element((By.XPATH, "//button[text()='Оформить заказ']"))
        close_button = self.find_element((By.XPATH, "//button[contains(@class, 'Modal_modal__close')]"))
        self.driver.execute_script("arguments[0].click();", close_button)
        
        self.wait.until(
            EC.invisibility_of_element_located((By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]"))
        )