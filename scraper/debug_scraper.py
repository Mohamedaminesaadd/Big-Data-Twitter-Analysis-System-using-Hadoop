# debug_scraper.py
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


AUTH_TOKEN = ".........................." 

options = Options()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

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

print(f"Page home : {driver.current_url}")

# Aller sur la recherche
driver.get("https://x.com/search?q=%23AI&src=typed_query&f=live")

# Afficher l'URL et le titre chaque seconde
for i in range(20):
    time.sleep(1)
    url   = driver.current_url
    titre = driver.title
    nb    = len(driver.find_elements(By.CSS_SELECTOR, 'article[data-testid="tweet"]'))
    print(f"  sec {i+1:02d} | tweets={nb} | titre={titre[:40]} | url={url[:50]}")
    if nb > 0:
        print(f"  ✅ Tweets trouvés à {i+1} secondes !")
        break

input("\nAppuie Entrée pour fermer...")
driver.quit()