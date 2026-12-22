from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

def test_login(setup):
    driver = setup

    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)

    login.enter_username("tomsmith")
    login.enter_password("SuperSecretPassword!")
    login.click_login()

    assert "Secure Area" in driver.page_source


def test_invalid_username(setup):
    driver = setup

    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)

    login.enter_username("wronguser")
    login.enter_password("SuperSecretPassword!")
    login.click_login()

    assert "Your username is invalid!" in driver.page_source

def test_invalid_password(setup):

    driver = setup

    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)

    login.enter_username("tomsmith")
    login.enter_password("wrongpassword")
    login.click_login()

    assert "Your password is invalid!" in driver.page_source

def test_empty_fields(setup):

    driver = setup

    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)

    login.click_login()

    assert "Your username is invalid!" in driver.page_source 
def test_success_message(setup):

    driver = setup

    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)

    login.enter_username("tomsmith")
    login.enter_password("SuperSecretPassword!")
    login.click_login()

    message = driver.find_element(
        By.ID, "flash"
    ).text

    assert "You logged into a secure area!" in message    
