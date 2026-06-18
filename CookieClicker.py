from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from time import sleep, time

# Chrome Setup
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

driver.get("https://ozh.github.io/cookieclicker/")

# Wait for page to load
sleep(5)

# Handle the language selection overlay if it appears
try:
    lang_eng = driver.find_element(by=By.ID, value="langSelect-EN")
    lang_eng.click()
    sleep(2)  # Wait for game interface to load after selecting language
except NoSuchElementException:
    pass

# Find the big cookie to click
cookie = driver.find_element(by=By.ID, value="bigCookie")

# Set timers
wait_time = 5
timeout = time() + wait_time  # Check for purchases every 5 seconds
five_min = time() + 60 * 5    # Run for 5 minutes

while True:
    try:
        cookie.click()
    except Exception:
        # Prevents crashing if an animation briefly blocks the cookie
        pass

    # Every 5 seconds, try to buy the most expensive item we can afford
    if time() > timeout:
        try:
            # Find all product elements in the store
            products = driver.find_elements(by=By.CSS_SELECTOR, value="div[id^='product']")

            # Find the most expensive item we can afford
            best_item = None
            for product in reversed(products):  # Start from most expensive (bottom of list)
                # Check if item is available and affordable (enabled class)
                if "enabled" in product.get_attribute("class"):
                    best_item = product
                    break

            # Buy the best item if found
            if best_item:
                best_item.click()
                print(f"Bought item: {best_item.get_attribute('id')}")

        except Exception as e:
            print("Skipped store check this round...")

        # Reset timer
        timeout = time() + wait_time

    # Stop after 5 minutes
    if time() > five_min:
        try:
            cookies_element = driver.find_element(by=By.ID, value="cookies")
            print(f"Final result: {cookies_element.text}")
        except NoSuchElementException:
            print("Couldn't get final cookie count")
        break