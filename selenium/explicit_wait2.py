"""Wait for the target booking price and solve the Selenium exercise."""

import math
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_argument('--headless=new')
options.page_load_strategy = 'eager'
with webdriver.Chrome(options=options) as browser:
    browser.get('https://suninjuly.github.io/explicit_wait2.html')
    WebDriverWait(browser, 20).until(
        EC.text_to_be_present_in_element((By.ID, 'price'), '$100')
    )
    browser.find_element(By.ID, 'book').click()
    x = int(browser.find_element(By.ID, 'input_value').text)
    answer = str(math.log(abs(12 * math.sin(x))))
    browser.find_element(By.ID, 'answer').send_keys(answer)
    browser.find_element(By.ID, 'solve').click()
    print(WebDriverWait(browser, 10).until(EC.alert_is_present()).text)
