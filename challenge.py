from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)


driver = webdriver.Chrome(options=chrome_options)

driver.get("https://appbrewery.github.io/fake-newsletter-signup/")


first_name = driver.find_element(By.NAME, value = "fName")
last_name = driver.find_element(By.NAME, value = "lName")
email = driver.find_element(By.NAME, value = "email")

first_name.send_keys("Lionel")
last_name.send_keys("Messi")
email.send_keys("leo@Messi.com")

submit = driver.find_element(By.CSS_SELECTOR, value="form button")
submit.click()