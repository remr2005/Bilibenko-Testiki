"""
Selenium тесты для zagadka2.html
Автоматизированная проверка функции вычитания с особой обработкой типов.
Формула: field1 - field2
"""
import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService

URL = "https://crimea-engineering.ru/lek/zagadka2.html"


def expected_result(field1: str, field2: str) -> float:
    """Вычисляет ожидаемый результат: field1 - field2."""
    def convert(value: str) -> float:
        if value == "":
            return 0
        try:
            return float(value)
        except ValueError:
            return ord(value[0])
    return convert(field1) - convert(field2)


@pytest.fixture(scope="module")
def browser():
    """Инициализация Firefox браузера."""
    options = FirefoxOptions()
    options.add_argument("--headless")
    options.binary_location = "/snap/firefox/current/usr/lib/firefox/firefox"
    
    driver = webdriver.Firefox(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


def submit_and_get_result(driver, field1_value: str, field2_value: str) -> str:
    """Заполняет форму и возвращает ответ сервера."""
    driver.get(URL)
    
    field1 = driver.find_element(By.ID, "field1")
    field2 = driver.find_element(By.ID, "field2")
    send_btn = driver.find_element(By.ID, "sendButton")
    
    field1.clear()
    field2.clear()
    
    if field1_value:
        field1.send_keys(field1_value)
    if field2_value:
        field2.send_keys(field2_value)
    
    send_btn.click()
    
    time.sleep(1)
    
    response = WebDriverWait(driver, 10).until(
        lambda d: d.find_element(By.ID, "responseText").text
    )
    return response


def extract_number(response: str) -> float:
    """Извлекает число из ответа вида 'Результат = X'."""
    import re
    match = re.search(r'Результат\s*=\s*(-?\d+\.?\d*)', response)
    if match:
        return float(match.group(1))
    raise ValueError(f"Не удалось извлечь число из: {response}")


class TestZagadka2:
    """Минимально достаточный набор тестов по классам эквивалентности."""
    
    # --- Класс E1 - E1: Два положительных целых числа ---
    def test_positive_minus_positive(self, browser):
        """10 - 3 = 7"""
        result = submit_and_get_result(browser, "10", "3")
        num = extract_number(result)
        assert num == 7, f"Ожидали 7, получили: {num}"
    
    def test_positive_minus_positive_negative_result(self, browser):
        """3 - 10 = -7 (отрицательный результат)"""
        result = submit_and_get_result(browser, "3", "10")
        num = extract_number(result)
        assert num == -7, f"Ожидали -7, получили: {num}"
    
    # --- Класс E2 - E1: Отрицательное - положительное ---
    def test_negative_minus_positive(self, browser):
        """-5 - 3 = -8"""
        result = submit_and_get_result(browser, "-5", "3")
        num = extract_number(result)
        assert num == -8, f"Ожидали -8, получили: {num}"
    
    # --- Класс E3: Ноль ---
    def test_zero_minus_number(self, browser):
        """0 - 5 = -5"""
        result = submit_and_get_result(browser, "0", "5")
        num = extract_number(result)
        assert num == -5, f"Ожидали -5, получили: {num}"
    
    def test_number_minus_zero(self, browser):
        """5 - 0 = 5"""
        result = submit_and_get_result(browser, "5", "0")
        num = extract_number(result)
        assert num == 5, f"Ожидали 5, получили: {num}"
    
    # --- Класс E4: Дробные числа ---
    def test_float_numbers(self, browser):
        """2.5 - 1.5 = 1"""
        result = submit_and_get_result(browser, "2.5", "1.5")
        num = extract_number(result)
        assert num == 1, f"Ожидали 1, получили: {num}"
    
    # --- Класс E5 + E1: Строка - число (ASCII) ---
    def test_string_minus_number(self, browser):
        """'abc' - 5 = 97 - 5 = 92 (ASCII 'a' = 97)"""
        result = submit_and_get_result(browser, "abc", "5")
        num = extract_number(result)
        assert num == 92, f"Ожидали 92, получили: {num}"
    
    def test_number_minus_string(self, browser):
        """5 - 'abc' = 5 - 97 = -92"""
        result = submit_and_get_result(browser, "5", "abc")
        num = extract_number(result)
        assert num == -92, f"Ожидали -92, получили: {num}"
    
    # --- Класс E6: Пустое поле ---
    def test_empty_minus_number(self, browser):
        """'' - 5 = 0 - 5 = -5"""
        result = submit_and_get_result(browser, "", "5")
        num = extract_number(result)
        assert num == -5, f"Ожидали -5, получили: {num}"
    
    # --- Класс E5 - E5: Две строки (ASCII) ---
    def test_two_strings(self, browser):
        """'z' - 'a' = 122 - 97 = 25"""
        result = submit_and_get_result(browser, "z", "a")
        num = extract_number(result)
        assert num == 25, f"Ожидали 25, получили: {num}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
