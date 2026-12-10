import pytest
import requests
from helpers import BASE_URL, generate_random_email, create_user, DEFAULT_PASSWORD, delete_user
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
    
    login_response = requests.post(
        f"{BASE_URL}/auth/login",  # <-- Используем BASE_URL
        json={"email": email, "password": DEFAULT_PASSWORD}
    )
    token = login_response.json()["accessToken"]
    
    yield {"email": email, "password": DEFAULT_PASSWORD}
    
    delete_user(token)