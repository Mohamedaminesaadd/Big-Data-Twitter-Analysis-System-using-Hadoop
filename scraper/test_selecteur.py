import time
from selenium import webdriver
from selenium.webdriver.common.by import By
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

# Authentification
driver.get("https://x.com")
time.sleep(3)
driver.add_cookie({'name': 'auth_token', 'value': AUTH_TOKEN, 'domain': '.x.com'})
driver.refresh()
time.sleep(5)

# Test
driver.get("https://x.com/search?q=%23AI&src=typed_query&f=live")
time.sleep(10)  # Attendre plus longtemps

print(f"URL : {driver.current_url}")
print(f"Titre : {driver.title}")

# Tester les sélecteurs
selecteurs = [
    'article[data-testid="tweet"]',
    'div[data-testid="tweetText"]',
    'div[lang]',
    'article',
]

for sel in selecteurs:
    nb = len(driver.find_elements(By.CSS_SELECTOR, sel))
    print(f"'{sel}' → {nb} éléments")

# Sauvegarder le HTML
with open("test_page.html", "w", encoding="utf-8") as f:
    f.write(driver.page_source)
print("\nHTML sauvegardé dans test_page.html")

input("Appuie sur Entrée pour fermer...")
driver.quit()