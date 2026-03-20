import os, json, time
from playwright.sync_api import sync_playwright

TARGET = "leoballar"
OUTPUT_DIR = 'liens_reels'
# Chemin du profil Firefox temporaire (copie pour éviter le verrou)
USER_DATA_DIR = "/tmp/profile_insta"

os.makedirs(OUTPUT_DIR, exist_ok=True)

with sync_playwright() as p:
    print(f"🦊 Connexion au profil Firefox ({os.path.basename(USER_DATA_DIR)})...")
    
    try:
        # Lancement avec les cookies existants
        context = p.firefox.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=True,
            viewport={'width': 414, 'height': 896},
            user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)'
        )
    except Exception as e:
        print(f"\n❌ ERREUR : Impossible d'accéder au profil Firefox.")
        print(f"Détail : {e}")
        print("\n👉 CONSEIL : Ferme toutes les fenêtres Firefox et réessaye.")
        exit(1)

    page = context.pages[0]
    
    print(f"🚀 Navigation vers @{TARGET}/reels/...")
    page.goto(f'https://www.instagram.com/{TARGET}/reels/', wait_until='domcontentloaded', timeout=60000)
    time.sleep(8)
    
    reels_urls = set()
    stagnant = 0
    max_stagnant = 12 # Plus de patience pour une collecte exhaustive

    print("📸 Collecte des liens Reels en cours...")
    while stagnant < max_stagnant:
        # Extraction des liens /reel/
        links = page.evaluate("""
            () => Array.from(document.querySelectorAll('a[href*="/reel/"]'))
                .map(a => a.href).filter(h => h && h.includes('/reel/') && !h.includes('/p/'))
        """)
        
        old_total = len(reels_urls)
        reels_urls.update(links)
        new_found = len(reels_urls) - old_total
        
        if new_found == 0:
            stagnant += 1
        else:
            stagnant = 0
        
        print(f'🎥 Liens collectés: {len(reels_urls)} (+{new_found}) | Stagnant: {stagnant}/{max_stagnant}')

        # Défilement progressif
        page.evaluate('window.scrollBy(0, window.innerHeight * 0.8)')
        time.sleep(3.5)

    context.close()

# Sauvegarde dans le JSON
output_path = f"{OUTPUT_DIR}/{TARGET}_links.json"
with open(output_path, 'w') as f:
    json.dump(list(sorted(reels_urls)), f, indent=2)

print(f"\n🎯 PHASE 1 TERMINÉE : {len(reels_urls)} liens sauvés dans '{output_path}'.")
print("\n👉 Tu peux maintenant vérifier le fichier JSON ou lancer la PHASE 2.")
