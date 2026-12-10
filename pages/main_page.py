import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from locators.main_page_locators import MainPageLocators

class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Закрыть любое всплывающее окно, если оно есть")
    def close_any_modal_if_present(self):
        try:
            close_btn = WebDriverWait(self.driver, 2).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'Modal_modal__close')]"))
            )
            self.driver.execute_script("arguments[0].click();", close_btn)
            self.wait.until(EC.invisibility_of_element_located((By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")))
        except:
            pass

    @allure.step("Клик по кнопке 'Конструктор'")
    def click_constructor(self):
        self.close_any_modal_if_present()
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.CONSTRUCTOR_BUTTON)).click()

    @allure.step("Клик по кнопке 'Лента заказов'")
    def click_order_feed(self):
        self.close_any_modal_if_present()
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_FEED_BUTTON)).click()

    @allure.step("Клик по ингредиенту 'Краторная булка N-200i'")
    def click_ingredient(self):
        self.close_any_modal_if_present()
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.BUN_INGREDIENT)).click()

    @allure.step("Ожидание появления всплывающего окна с деталями")
    def wait_for_modal(self):
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.INGREDIENT_DETAILS_TITLE))

    @allure.step("Закрытие всплывающего окна кликом по крестику")
    def close_modal(self):
        self.driver.find_element(*MainPageLocators.CLOSE_MODAL_BUTTON).click()

    @allure.step("Получение значения счетчика ингредиента")
    def get_ingredient_counter(self):
        return self.driver.find_element(*MainPageLocators.INGREDIENT_COUNTER).text

    @allure.step("Перетаскивание ингредиента в заказ")
    def add_ingredient_to_order(self):
        drop_zone = self.wait.until(EC.visibility_of_element_located(MainPageLocators.DROP_ZONE_TOP_BUN))
        ingredient = self.driver.find_element(*MainPageLocators.BUN_INGREDIENT)
        
        self.driver.execute_script("""
            function createEvent(typeOfEvent) {
                var event = document.createEvent("CustomEvent");
                event.initCustomEvent(typeOfEvent, true, true, null);
                event.dataTransfer = {
                    data: {},
                    setData: function(key, value) { this.data[key] = value; },
                    getData: function(key) { return this.data[key]; }
                };
                return event;
            }
            function dispatchEvent(element, event, transferData) {
                if (transferData !== undefined) {
                    event.dataTransfer = transferData;
                }
                if (element.dispatchEvent) {
                    element.dispatchEvent(event);
                } else if (element.fireEvent) {
                    element.fireEvent("on" + event.type, event);
                }
            }
            var source = arguments[0];
            var target = arguments[1];
            var dragStartEvent = createEvent('dragstart');
            dispatchEvent(source, dragStartEvent);
            var dropEvent = createEvent('drop');
            dispatchEvent(target, dropEvent, dragStartEvent.dataTransfer);
            var dragEndEvent = createEvent('dragend');
            dispatchEvent(source, dragEndEvent, dragStartEvent.dataTransfer);
        """, ingredient, drop_zone) 
        # Все способы сделать перетаскивание в firefox, которые пришли в голову, перепробовала, нашла такой костыль

    @allure.step("Оформление заказа")
    def create_order(self):
        self.add_ingredient_to_order()
        
        order_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='Оформить заказ']"))
        )
        order_button.click()
        
        close_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'Modal_modal__close')]"))
        )
        
        self.driver.execute_script("arguments[0].click();", close_button)
        
        self.wait.until(
            EC.invisibility_of_element_located((By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]"))
        )