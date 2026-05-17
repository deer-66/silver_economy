import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class TestVoiceBroadcast:
    def test_voice_search_button_exists(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        voice_search_bar = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".voice-search-bar"))
        )
        assert voice_search_bar.is_displayed()
        assert "语音搜索" in voice_search_bar.text

    def test_voice_search_icon_exists(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        voice_icon = driver.find_element(By.CSS_SELECTOR, ".voice-search-icon")
        assert voice_icon.is_displayed()

    def test_speech_synthesis_api_available(self, driver, wait):
        driver.get(BASE_URL)
        time.sleep(2)

        has_speech_api = driver.execute_script(
            "return 'speechSynthesis' in window"
        )
        assert has_speech_api == True

    def test_speech_recognition_api_available(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        has_speech_recognition = driver.execute_script(
            "return 'webkitSpeechRecognition' in window || 'SpeechRecognition' in window"
        )
        assert has_speech_recognition == True

    def test_voice_status_animation(self, driver, wait):
        home_search_bar = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".search-bar"))
        )
        home_search_bar.click()

        time.sleep(2)

        voice_search_bar = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".voice-search-bar"))
        )
        voice_search_bar.click()

        time.sleep(1)

        voice_status = driver.find_elements(By.CSS_SELECTOR, ".voice-status")
        if voice_status:
            assert "聆听" in voice_status[0].text or voice_status[0].is_displayed()
