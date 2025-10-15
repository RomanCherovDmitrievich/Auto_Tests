from requests import options
from selenium.webdriver.common.by import By
import time
from pages import homepage
from pages.homepage import HomePage
from pages.product import ProductPage

def test_open_s6(browser):

    homepage = HomePage(browser)
    homepage.open()
    homepage.click_galaxy_s6()
    product_page = ProductPage(browser)
    product_page.check_tittle_is('Samsung galaxy s6')

def test_two_monitors(browser):
    homepage = HomePage(browser)
    homepage.open()
    homepage.click_monitors()
    time.sleep(2) # Не делай так никогда
    homepage.check_products(2)
