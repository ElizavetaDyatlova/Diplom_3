from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from data.urls import UI_BASE_URL

class TestLogin:
    def test_login(self, driver, test_user):
        login_page = LoginPage(driver)
        login_page.open(f"{UI_BASE_URL}/login")
        login_page.login(test_user["email"], test_user["password"])
        
        WebDriverWait(driver, 10).until(EC.url_to_be(f"{UI_BASE_URL}/"))
        assert driver.current_url == f"{UI_BASE_URL}/"