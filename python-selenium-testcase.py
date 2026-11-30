
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configure Chrome for headless execution
options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

# 1. Start WebDriver
driver = webdriver.Chrome(options=options)

try:
    # 2. Open web application
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    # 3. Retrieve page title
    print("Page Title:", driver.title)

    # 4. Find text box
    text_box = driver.find_element(By.NAME, "my-text")

    # 5. Enter text
    text_box.send_keys("Hello Selenium!")

    # 6. Find and click Submit button
    submit_button = driver.find_element(By.TAG_NAME, "button")
    submit_button.click()

    # 7. Wait for result
    message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "message"))
    )

    print("Result:", message.text)

finally:
    # 8. Close browser
    driver.quit()

