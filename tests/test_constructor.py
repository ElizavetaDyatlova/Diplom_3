from selenium.webdriver.common.by import By
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_constructor_transition(driver):
    main_page = MainPage(driver)
    driver.get("https://stellarburgers.education-services.ru/")
    main_page.click_constructor()
    assert driver.find_element(*MainPageLocators.CONSTRUCTOR_TITLE).is_displayed()

def test_order_feed_transition(driver):
    main_page = MainPage(driver)
    driver.get("https://stellarburgers.education-services.ru/")
    main_page.click_order_feed()

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.XPATH, "//h1[contains(text(), 'Лента заказов')]"), "Лента заказов")
    )

def test_ingredient_modal(driver):
    main_page = MainPage(driver)
    driver.get("https://stellarburgers.education-services.ru/")
    main_page.click_ingredient()
    main_page.wait_for_modal()
    assert "Детали ингредиента" in driver.page_source
    main_page.close_modal()
    main_page.wait.until(EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY))

def test_ingredient_counter_increases(driver):
    main_page = MainPage(driver)
    driver.get("https://stellarburgers.education-services.ru/")
    
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(MainPageLocators.BUN_INGREDIENT)
    )
    
    counter_before = main_page.get_ingredient_counter()
    print(f"Значение счётчика ДО: '{counter_before}'")
    
    main_page.add_ingredient_to_order()
    
    import time
    time.sleep(1)
    
    counter_after = main_page.get_ingredient_counter()
    print(f"Значение счетчика ПОСЛЕ: '{counter_after}'")
    
    assert int(counter_after) > int(counter_before) if counter_before else int(counter_after) > 0