from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
import time
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://ozh.github.io/cookieclicker/")

# articles = driver.find_element(By.XPATH, value='//*[@id="articlecount"]/ul/li[2]/a[1]')

# articles.click()

driver.maximize_window()

sleep(1)

language_button = driver.find_element(By.XPATH, value='//*[@id="langSelect-EN"]')
language_button.click()

sleep(1)

cookie = driver.find_element(By.CSS_SELECTOR, value="#bigCookie")

timer = time.time()
last_upgrade = time.time()




while time.time() - timer < 60:
    cookie.click()
    if time.time() - last_upgrade > 5:
        upgrades_available = driver.find_elements(By.CSS_SELECTOR, value=".product.unlocked.enabled")
        best_upgrade = upgrades_available[0]
        for upgrade in upgrades_available:
            if int(upgrade.text.split()[1]) > int(best_upgrade.text.split()[1]):
                best_upgrade = upgrade
        best_upgrade.click()
        last_upgrade = time.time()





