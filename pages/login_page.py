import allure
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
    @allure.step("Ввод email")
    def enter_email(self, email):
        self.find_element(LoginPageLocators.EMAIL_INPUT).send_keys(email)

    @allure.step("Ввод пароля")
    def enter_password(self, password):
        self.find_element(LoginPageLocators.PASSWORD_INPUT).send_keys(password)

    @allure.step("Нажатие кнопки 'Войти'")
    def click_login(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Авторизация пользователя")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()