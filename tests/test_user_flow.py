import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class TestUserFlow:
    def test_home_page_load(self, driver, wait):
        title = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".home-container"))
        )
        assert title.is_displayed()

        banner = driver.find_element(By.CSS_SELECTOR, ".banner-swiper")
        assert banner.is_displayed()

        categories = driver.find_elements(By.CSS_SELECTOR, ".category-item")
        assert len(categories) == 8

    def test_product_display(self, driver, wait):
        products = driver.find_elements(By.CSS_SELECTOR, ".product-card")
        assert len(products) > 0

    def test_category_navigation(self, driver, wait):
        category_items = driver.find_elements(By.CSS_SELECTOR, ".category-item")
        assert len(category_items) > 0

        category_items[0].click()
        time.sleep(2)

        assert "/category" in driver.current_url

    def test_login_page_access(self, driver, wait):
        driver.get(f"{BASE_URL}/login")
        time.sleep(2)

        phone_input = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='tel']"))
        )
        assert phone_input.is_displayed()

    def test_profile_page_load(self, driver, wait):
        driver.get(f"{BASE_URL}/profile")
        time.sleep(2)

        profile_container = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".profile-container"))
        )
        assert profile_container.is_displayed()

    def test_order_list_page(self, driver, wait):
        driver.get(f"{BASE_URL}/orders")
        time.sleep(2)

        order_tabs = driver.find_elements(By.CSS_SELECTOR, ".tab-item")
        assert len(order_tabs) > 0

    def test_settings_page(self, driver, wait):
        driver.get(f"{BASE_URL}/settings")
        time.sleep(2)

        settings_container = driver.find_element(By.CSS_SELECTOR, ".settings-container")
        assert settings_container.is_displayed()
