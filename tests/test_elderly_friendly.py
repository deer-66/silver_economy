import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class TestElderlyFriendly:
    def test_large_font_size(self, driver, wait):
        product_names = driver.find_elements(By.CSS_SELECTOR, ".product-name")
        for name in product_names:
            font_size = name.value_of_css_property("font-size")
            assert float(font_size.replace("px", "")) >= 16

    def test_button_size(self, driver, wait):
        buttons = driver.find_elements(By.CSS_SELECTOR, ".add-cart-btn")
        for btn in buttons:
            height = btn.size["height"]
            assert height >= 44

    def test_high_contrast_colors(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        search_btn = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".search-btn"))
        )
        bg_color = search_btn.value_of_css_property("background-color")
        assert "rgb(230, 77, 0)" in bg_color or "rgba(230, 77, 0" in bg_color

    def test_voice_button_visible(self, driver, wait):
        voice_btn = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".voice-btn"))
        )
        assert voice_btn.is_displayed()

    def test_tab_bar_accessible(self, driver, wait):
        driver.get(f"{BASE_URL}/")
        time.sleep(1)

        tab_bar = driver.find_elements(By.CSS_SELECTOR, ".tab-bar")
        if tab_bar:
            assert tab_bar[0].is_displayed()
