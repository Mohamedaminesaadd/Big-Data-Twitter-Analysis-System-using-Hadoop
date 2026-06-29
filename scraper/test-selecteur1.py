# test_rapide.py
import time
from selenium import webdriver
from selenium.webdriver.common.by import By  # ← corrigé
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

AUTH_TOKEN = "" 

options = Options()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# Auth
driver.get("https://x.com")
time.sleep(4)
driver.add_cookie({'name': 'auth_token', 'value': AUTH_TOKEN, 'domain': '.x.com'})
driver.refresh()
time.sleep(8)

# Test scraping
driver.get("https://x.com/search?q=%23AI&src=typed_query&f=live")
print("⏳ Attente 10 sec...")
time.sleep(10)

nb = len(driver.find_elements(By.CSS_SELECTOR, 'article[data-testid="tweet"]'))
print(f"Après 10 sec : {nb} tweets")

time.sleep(5)
nb = len(driver.find_elements(By.CSS_SELECTOR, 'article[data-testid="tweet"]'))
print(f"Après 15 sec : {nb} tweets")

time.sleep(5)
nb = len(driver.find_elements(By.CSS_SELECTOR, 'article[data-testid="tweet"]'))
print(f"Après 20 sec : {nb} tweets")

input("Appuie Entrée pour fermer...")
driver.quit()