import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

BASE_URL = "http://localhost:3002"

class TestSearch:
    def test_search_page_open(self, driver, wait):
        driver.get(BASE_URL)
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)
        assert "/search" in driver.current_url
        assert wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".search-container")))

    def test_search_by_keyword(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        search_input = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".search-input"))
        )
        search_input.clear()
        search_input.send_keys("血压计")

        search_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-btn"))
        )
        search_btn.click()

        time.sleep(2)

        results = driver.find_elements(By.CSS_SELECTOR, ".product-card")
        assert len(results) > 0

    def test_hot_search_click(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        hot_tag = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".hot-tag"))
        )
        hot_text = hot_tag.text
        hot_tag.click()

        time.sleep(2)

        search_input = driver.find_element(By.CSS_SELECTOR, ".search-input")
        assert search_input.get_attribute("value") == hot_text

    def test_clear_search_keyword(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        search_input = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".search-input"))
        )
        search_input.clear()
        search_input.send_keys("测试关键词")

        clear_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".clear-btn"))
        )
        clear_btn.click()

        assert search_input.get_attribute("value") == ""

    def test_empty_search_result(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        search_input = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".search-input"))
        )
        search_input.clear()
        search_input.send_keys("abcdefg1234567")

        search_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-btn"))
        )
        search_btn.click()

        time.sleep(2)

        empty_text = driver.find_elements(By.CSS_SELECTOR, ".empty-text")
        assert len(empty_text) > 0

    def test_search_history_saved(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        search_input = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".search-input"))
        )
        search_input.clear()
        search_input.send_keys("智能手环")

        search_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-btn"))
        )
        search_btn.click()

        time.sleep(2)

        back_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".back-btn"))
        )
        back_btn.click()

        time.sleep(1)

        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        history_tags = driver.find_elements(By.CSS_SELECTOR, ".history-tag")
        assert len(history_tags) > 0
