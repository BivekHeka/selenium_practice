from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://en.wikipedia.org/wiki/Main_Page")

# 1. Click article count
article_count = driver.find_element(By.CSS_SELECTOR, "#articlecount a")
article_count.click()

# 2. Click Pages text link
all_portals = driver.find_element(By.LINK_TEXT, value="Pages")
all_portals.click()

# 3. Explicitly wait for the universal search box on the new page
search = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='search']"))
)

search.send_keys("Messi", Keys.ENTER)