import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import chromedriver_autoinstaller

# Automatically install ChromeDriver
chromedriver_autoinstaller.install()

# Initialize Chrome
driver = webdriver.Chrome()

try:
    # Step 1: Open Google
    driver.get("https://www.google.com")
    print("Opened Google...")

    # Step 2: Find the search bar and type a query
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("Financial Engineering")
    search_box.submit()
    print("Searched for Financial Engineering...")

    # Step 3: Wait for the results to load
    time.sleep(3)

    # Step 4: Save a screenshot of the search results
    driver.save_screenshot("search_result.png")
    print("Screenshot saved as search_result.png")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    # Step 5: Wait a bit before closing
    time.sleep(2)
    driver.quit()
    print("Browser closed successfully.")
