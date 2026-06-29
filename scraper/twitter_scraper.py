import time
import random
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

# ============================================
# CONFIGURATION
# ============================================

AUTH_TOKEN = "" 
NB_MAX_TWEETS_PAR_HASHTAG = 300
FICHIER_SORTIE_CSV = "tweets_IT.csv"
FICHIER_SORTIE_TXT = "tweets_IT.txt"

# ============================================
# TOUS LES HASHTAGS IT
# ============================================
HASHTAGS_IT = [
    # --- Intelligence Artificielle ---
    "#AI", "#IA", "#ArtificialIntelligence", "#MachineLearning",
    "#DeepLearning", "#NeuralNetwork", "#ChatGPT", "#GPT4", "#GPT5",
    "#LLM", "#NLP", "#ComputerVision", "#Gemini", "#Copilot",
    "#GenerativeAI", "#PromptEngineering", "#OpenAI", "#HuggingFace",

    # --- Big Data ---
    "#BigData", "#Hadoop", "#Spark", "#ApacheSpark", "#Hive",
    "#DataLake", "#DataWarehouse", "#ETL", "#Kafka", "#Flink",
    "#DataEngineering", "#DataPipeline", "#DataScience", "#DataAnalysis",
    "#DataMining", "#DataVisualization", "#Tableau", "#PowerBI",

    # --- Cloud Computing ---
    "#Cloud", "#CloudComputing", "#AWS", "#Azure", "#GoogleCloud",
    "#GCP", "#Serverless", "#CloudNative",
    "#Kubernetes", "#Docker", "#DevOps", "#CI_CD", "#Terraform",
    "#OpenStack", "#Virtualization", "#SaaS", "#PaaS", "#IaaS",

    # --- Programmation ---
    "#Python", "#JavaScript", "#Java", "#CSharp", "#CPlusPlus",
    "#Rust", "#Go", "#TypeScript", "#PHP", "#Swift", "#Kotlin",
    "#R", "#Scala", "#Bash", "#SQL", "#NoSQL",
    "#Programming", "#Coding", "#Developer", "#SoftwareEngineering",
    "#Backend", "#Frontend", "#FullStack", "#WebDev", "#MobileDev",
    "#API", "#REST", "#GraphQL",

    # --- Bases de données ---
    "#MySQL", "#PostgreSQL", "#MongoDB", "#Redis", "#Cassandra",
    "#Oracle", "#SQLServer", "#ElasticSearch", "#Neo4j", "#Database",

    # --- Cybersécurité ---
    "#CyberSecurity", "#InfoSec", "#Hacking", "#EthicalHacking",
    "#Pentest", "#NetworkSecurity", "#Malware", "#Ransomware",
    "#DataPrivacy", "#GDPR", "#ZeroTrust", "#SOC", "#CTF",

    # --- Réseaux & Infrastructure ---
    "#Networking", "#5G", "#IoT", "#InternetOfThings", "#EdgeComputing",
    "#SDN", "#WiFi6", "#Blockchain", "#Web3",

    # --- Outils & Frameworks ---
    "#GitHub", "#Git", "#Linux", "#OpenSource", "#VSCode",
    "#TensorFlow", "#PyTorch", "#Pandas", "#Numpy",
    "#FastAPI", "#Django", "#React", "#NodeJS", "#Angular",

    # --- Tendances IT ---
    "#Tech", "#Technology", "#IT", "#DigitalTransformation",
    "#Innovation", "#Startup", "#Agile", "#Scrum",
    "#ComputerScience", "#Quantum", "#AR", "#VR", "#Metaverse"
]

# ============================================
# DÉLAIS ANTI-BLOCAGE
# ============================================
DELAI_ENTRE_SCROLL   = (5, 10)
DELAI_ENTRE_TWEETS   = (0.3, 0.8)
DELAI_ENTRE_HASHTAGS = (30, 60)
DELAI_GRANDE_PAUSE   = (120, 240)
PAUSE_TOUS_LES       = 6

# ============================================
# FONCTIONS UTILITAIRES
# ============================================

def pause_humaine(mini, maxi, raison=""):
    duree = random.uniform(mini, maxi)
    if raison:
        print(f"  ⏳ Pause {raison} : {duree:.1f} sec...")
    time.sleep(duree)

def simuler_scroll_humain(driver):
    pas = random.randint(300, 700)
    position = driver.execute_script("return window.pageYOffset")
    driver.execute_script(f"window.scrollTo(0, {position + pas});")
    if random.random() < 0.2:
        time.sleep(random.uniform(0.5, 1.2))
        driver.execute_script(
            f"window.scrollTo(0, {position + pas - random.randint(50, 150)});"
        )

def verifier_si_bloque(driver):
    url  = driver.current_url.lower()
    page = driver.page_source.lower()

    if "x.com/login" in url or "x.com/i/flow/login" in url:
        print("Redirigé vers login — AUTH_TOKEN expiré !")
        return True
    if "account suspended" in page:
        print("Compte suspendu !")
        return True
    if "confirm you're not a robot" in page or "unusual activity" in page:
        print("Captcha ! Pause 10 minutes...")
        time.sleep(600)
        driver.refresh()
        time.sleep(15)
        return True
    return False

def verifier_connexion(driver):
    print("🔎 Vérification de la connexion...")
    driver.get("https://x.com/home")
    time.sleep(8)
    url = driver.current_url.lower()
    if "home" in url:
        print("✅ Connexion confirmée !\n")
        return True
    elif "login" in url:
        print("❌ AUTH_TOKEN invalide !")
        print("   → x.com → F12 → Application → Cookies → auth_token")
        return False
    else:
        print(f"⚠️ URL : {url} — on continue quand même")
        return True

def tester_recherche(driver):
    """Tester si la recherche fonctionne avec un hashtag simple"""
    print("\n🧪 Test de recherche avec #AI...")
    driver.get("https://x.com/search?q=%23AI&src=typed_query&f=live")
    time.sleep(5)
    
    # Vérifier si des tweets apparaissent
    tweets = driver.find_elements(By.CSS_SELECTOR, 'article[data-testid="tweet"]')
    if len(tweets) > 0:
        print(f"✅ Recherche OK : {len(tweets)} tweets trouvés")
        return True
    else:
        print("❌ Problème de recherche - aucun tweet trouvé")
        
        # Vérifier si on est sur la page de login
        if "login" in driver.current_url.lower():
            print("🔑 Redirigé vers login - cookie expiré")
        return False

def configure_driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    service = Service(ChromeDriverManager().install())
    driver  = webdriver.Chrome(service=service, options=options)
    driver.execute_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    )
    return driver

def injecter_auth_token(driver, token):
    print("🔑 Authentification en cours...")
    driver.get("https://x.com")
    pause_humaine(3, 6)
    driver.add_cookie({
        'name'  : 'auth_token',
        'value' : token,
        'domain': '.x.com'
    })
    driver.refresh()
    pause_humaine(7, 12, "après authentification")

    if "x.com/login" in driver.current_url.lower():
        print("❌ Échec — AUTH_TOKEN invalide !")
        return False
    print("✅ Authentification réussie !")
    return True

def attendre_tweets(driver):
    """
    Attendre que les tweets se chargent avec meilleure détection
    """
    print("  ⏱️  Attente tweets...")
    
    # Attendre un peu plus longtemps au début
    time.sleep(3)
    
    for i in range(1, 20):  # 20 secondes max
        time.sleep(1)
        nb = len(driver.find_elements(
            By.CSS_SELECTOR, 'article[data-testid="tweet"]'
        ))
        print(f"  ⏱️  sec {i:02d} → {nb} tweets")
        
        if nb > 0:
            print(f"  ✅ {nb} tweets chargés en {i} sec !")
            return True
        
        # Scroll progressif toutes les 3 secondes
        if i % 3 == 0:
            driver.execute_script(f"window.scrollTo(0, {i * 200});")
    
    print("  ❌ Aucun tweet trouvé")
    return False

# ============================================
# SCRAPING PRINCIPAL
# ============================================

def scraper_un_hashtag(driver, hashtag, max_tweets):
    # Encoder correctement le hashtag (enlever le # pour l'URL)
    tag_sans_diese = hashtag.replace('#', '')
    url = f"https://x.com/search?q=%23{tag_sans_diese}&src=typed_query&f=live"
    print(f"\n🔍 Scraping : {hashtag} → {url}")
    
    driver.get(url)

    if verifier_si_bloque(driver):
        return []

    if not attendre_tweets(driver):
        return []

    tweets_data = []
    dernier_nb  = 0
    tentatives  = 0

    while len(tweets_data) < max_tweets and tentatives < 8:

        if verifier_si_bloque(driver):
            break

        tweets = driver.find_elements(
            By.CSS_SELECTOR, 'article[data-testid="tweet"]'
        )
        print(f"  📊 {len(tweets)} tweets visibles")

        for tweet in tweets[len(tweets_data):]:
            try:
                try:
                    texte = tweet.find_element(
                        By.CSS_SELECTOR, 'div[lang]'
                    ).text
                except NoSuchElementException:
                    texte = ""

                try:
                    timestamp = tweet.find_element(
                        By.TAG_NAME, "time"
                    ).get_attribute("datetime")
                except NoSuchElementException:
                    timestamp = ""

                try:
                    utilisateur = tweet.find_element(
                        By.CSS_SELECTOR, 'div[data-testid="User-Name"]'
                    ).text.replace('\n', ' ')
                except NoSuchElementException:
                    utilisateur = ""

                try:
                    likes = tweet.find_element(
                        By.CSS_SELECTOR, 'button[data-testid="like"]'
                    ).get_attribute("aria-label")
                except NoSuchElementException:
                    likes = "0"

                try:
                    retweets = tweet.find_element(
                        By.CSS_SELECTOR, 'button[data-testid="retweet"]'
                    ).get_attribute("aria-label")
                except NoSuchElementException:
                    retweets = "0"

                tous_hashtags = [
                    mot.lower() for mot in texte.split() if mot.startswith('#')
                ]

                if texte:
                    tweets_data.append({
                        'hashtag_recherche': hashtag,
                        'tous_hashtags'    : ', '.join(tous_hashtags),
                        'utilisateur'      : utilisateur,
                        'timestamp'        : timestamp,
                        'texte'            : texte,
                        'likes'            : likes,
                        'retweets'         : retweets,
                        'nb_hashtags'      : len(tous_hashtags)
                    })

                    print(f"  ✅ [{len(tweets_data)}/{max_tweets}] "
                          f"{utilisateur[:20]:<20} | {tous_hashtags}")

                    pause_humaine(*DELAI_ENTRE_TWEETS)

                if len(tweets_data) >= max_tweets:
                    break

            except Exception as e:
                print(f"  ⚠️ Erreur extraction: {e}")
                continue

        if len(tweets_data) < max_tweets:
            simuler_scroll_humain(driver)
            pause_humaine(*DELAI_ENTRE_SCROLL, "scroll")

            if len(tweets_data) == dernier_nb:
                tentatives += 1
                print(f"  ⏳ Pas de nouveaux tweets ({tentatives}/8)")
                pause_humaine(8, 15)
            else:
                tentatives = 0

            dernier_nb = len(tweets_data)

    print(f"  🎯 {len(tweets_data)} tweets collectés pour {hashtag}")
    return tweets_data

# ============================================
# SAUVEGARDE
# ============================================

def sauvegarder_pour_hadoop(tous_tweets, fichier_txt):
    with open(fichier_txt, "w", encoding="utf-8") as f:
        for tweet in tous_tweets:
            f.write(tweet.get('texte', '') + "\n")
    print(f"\n📦 Fichier Hadoop prêt : {fichier_txt}")
    print(f"   → {len(tous_tweets)} lignes pour MapReduce")

def afficher_statistiques(tous_tweets):
    from collections import Counter
    print("\n" + "="*55)
    print("📊  STATISTIQUES FINALES")
    print("="*55)

    tous_tags = []
    for tweet in tous_tweets:
        tags = [
            m.lower() for m in tweet.get('texte', '').split()
            if m.startswith('#')
        ]
        tous_tags.extend(tags)

    print(f"  Total tweets     : {len(tous_tweets):,}")
    print(f"  Total hashtags   : {len(tous_tags):,}")
    print(f"  Uniques          : {len(set(tous_tags)):,}")
    print(f"\n  🏆 TOP 20 HASHTAGS IT :")
    print(f"  {'Hashtag':<30} {'Count':>6}  Barre")
    print(f"  {'-'*55}")

    for tag, count in Counter(tous_tags).most_common(20):
        barre = "█" * (count // 20)
        print(f"  {tag:<30} {count:>6}  {barre}")

    print("\n" + "="*55)
    print("  ➡️  PROCHAINE ÉTAPE HADOOP :")
    print("  hdfs dfs -put tweets_IT.txt /projet_twitter/input/")
    print("="*55)

# ============================================
# MAIN
# ============================================

def main():
    driver      = None
    tous_tweets = []

    try:
        print("="*55)
        print("🚀  SCRAPER IT — ANTI-BLOCAGE")
        print("="*55)
        print(f"📋  {len(HASHTAGS_IT)} hashtags")
        print(f"🎯  {NB_MAX_TWEETS_PAR_HASHTAG} tweets par hashtag")
        print(f"📦  Objectif : ~{len(HASHTAGS_IT) * NB_MAX_TWEETS_PAR_HASHTAG:,} tweets\n")

        driver = configure_driver()

        if not injecter_auth_token(driver, AUTH_TOKEN):
            print("\n💡 COMMENT TROUVER TON AUTH_TOKEN :")
            print("   1. Ouvre x.com dans Chrome")
            print("   2. Connecte-toi à ton compte")
            print("   3. F12 → Application → Cookies → x.com")
            print("   4. Cherche 'auth_token' → copie la valeur")
            return

        if not verifier_connexion(driver):
            return

        # TEST : Vérifier que la recherche fonctionne
        if not tester_recherche(driver):
            print("\n❌ La recherche ne fonctionne pas. Arrêt du script.")
            print("   Suggestions :")
            print("   1. Reconnecte-toi manuellement sur x.com")
            print("   2. Vérifie que ton auth_token est toujours valide")
            print("   3. Essaie avec un navigateur normal pour voir si la recherche #AI fonctionne")
            return

        for i, hashtag in enumerate(HASHTAGS_IT, 1):
            print(f"\n{'='*55}")
            print(f"  [{i}/{len(HASHTAGS_IT)}]  {hashtag}")
            print(f"{'='*55}")

            tweets = scraper_un_hashtag(driver, hashtag, NB_MAX_TWEETS_PAR_HASHTAG)
            tous_tweets.extend(tweets)
            print(f"  📈 Total cumulé : {len(tous_tweets):,} tweets")

            # Backup tous les 10 hashtags
            if i % 10 == 0:
                df_temp = pd.DataFrame(tous_tweets)
                nom_backup = f"backup_{i}_hashtags.csv"
                df_temp.to_csv(nom_backup, index=False, encoding='utf-8')
                print(f"  💾 Backup : {nom_backup}")

            # Grande pause tous les 6 hashtags
            if i % PAUSE_TOUS_LES == 0 and i < len(HASHTAGS_IT):
                duree = random.uniform(*DELAI_GRANDE_PAUSE)
                print(f"\n  ☕ GRANDE PAUSE : {duree/60:.1f} minutes...")
                time.sleep(duree)
            elif i < len(HASHTAGS_IT):
                pause_humaine(
                    *DELAI_ENTRE_HASHTAGS,
                    f"avant '{HASHTAGS_IT[i]}'"
                )

        # Sauvegarde finale
        df_final = pd.DataFrame(tous_tweets)
        df_final.to_csv(FICHIER_SORTIE_CSV, index=False, encoding='utf-8')
        print(f"\n💾 CSV final : {FICHIER_SORTIE_CSV}")

        sauvegarder_pour_hadoop(tous_tweets, FICHIER_SORTIE_TXT)
        afficher_statistiques(tous_tweets)

    except KeyboardInterrupt:
        print("\n\n⛔ Arrêt manuel (Ctrl+C) !")
        if tous_tweets:
            pd.DataFrame(tous_tweets).to_csv(
                "sauvegarde_urgence.csv", index=False, encoding='utf-8'
            )
            sauvegarder_pour_hadoop(tous_tweets, "tweets_IT_urgence.txt")
            print(f"💾 {len(tous_tweets):,} tweets sauvegardés !")

    except Exception as e:
        print(f"\n💥 Erreur : {e}")
        if tous_tweets:
            pd.DataFrame(tous_tweets).to_csv(
                "sauvegarde_urgence.csv", index=False, encoding='utf-8'
            )
            print(f"💾 Sauvegarde urgence : {len(tous_tweets):,} tweets !")

    finally:
        if driver:
            print("\n👋 Fermeture navigateur")
            driver.quit()

if __name__ == "__main__":
    main()