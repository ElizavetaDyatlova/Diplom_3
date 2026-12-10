from selenium.webdriver.common.by import By

class MainPageLocators:

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")

    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")

    BUN_INGREDIENT = (By.XPATH, "//p[text()='Краторная булка N-200i']")

    INGREDIENT_DETAILS_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")

    CLOSE_MODAL_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

    INGREDIENT_COUNTER = (By.XPATH, "//p[text()='Краторная булка N-200i']/..//p[contains(@class, 'counter_counter__num')]")

    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")

    INGREDIENT_COUNTER = (By.XPATH, "//p[text()='Краторная булка N-200i']/..//p[contains(@class, 'counter_counter__num')]")

    DROP_ZONE_TOP_BUN = (By.XPATH, "//li[contains(@class, 'BurgerConstructor_basket__listItem')]")