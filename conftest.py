import pytest
from helpers import generate_random_email, create_user, DEFAULT_PASSWORD
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser_name = request.param
    
    if browser_name == "chrome":
        options = ChromeOptions()
        driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        driver = webdriver.Firefox(options=options)
    
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def test_user():
    email = generate_random_email()
    create_user(email)
    return {"email": email, "password": DEFAULT_PASSWORD}