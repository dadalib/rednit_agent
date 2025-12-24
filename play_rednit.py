
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Launch browser
driver = webdriver.Chrome()  # Ensure you have ChromeDriver installed
driver.get("https://www.example.com")

# Example: Search something
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Automation with Python")
search_box.send_keys(Keys.RETURN)

time.sleep(5)
driver.quit()
