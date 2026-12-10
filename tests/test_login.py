from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

class TestLogin:
    def test_login(self, driver, test_user):
        driver.get("https://stellarburgers.education-services.ru/login")
        login_page = LoginPage(driver)
        
        login_page.login(test_user["email"], test_user["password"])
        
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )
        assert driver.current_url == "https://stellarburgers.education-services.ru/"