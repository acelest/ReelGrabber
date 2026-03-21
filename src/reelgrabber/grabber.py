import os
import json
import time
from playwright.sync_api import sync_playwright

def collect_reels(username, max_reels=100):
    """
    Collecte les liens des Reels Instagram pour un utilisateur donné.
    Utilise Playwright avec un profil Firefox persistant.
    """
    data_dir = os.path.join("data", username)
    
    # Check for PRO status (hardcoded for now as per user request)
    IS_PRO = os.getenv("REELGRABBER_PRO") == "1"
    
    # Multi-creator limit (FREE = 1)
    if not IS_PRO:
        root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        data_parent = os.path.join(root_dir, "data")
        if os.path.exists(data_parent):
            existing_creators = [d for d in os.listdir(data_parent) if os.path.isdir(os.path.join(data_parent, d))]
            # We allow collection if we are updating an existing creator or if it's the first one
            if len(existing_creators) >= 1 and username not in existing_creators:
                print(f"⚠️  Mode FREE : Limité à 1 seul créateur (tu as déjà {existing_creators}).")
                print("👉 Passe en PRO (€5) pour débloquer les créateurs illimités !")
                return

    os.makedirs(data_dir, exist_ok=True)
    json_path = os.path.join(data_dir, "reels.json")
    
    # Configuration du profil Firefox persistant
    # On le place dans le dossier config/ du projet pour qu'il soit local au repo
    root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    user_data_dir = os.path.join(root_dir, "config", "firefox_profile")
    os.makedirs(user_data_dir, exist_ok=True)

    # Charger les reels existants pour éviter les doublons
    existing_reels = {}
    if os.path.exists(json_path):
        try:
            with open(json_path, 'r') as f:
                data = json.load(f)
                existing_reels = {item['shortcode']: item for item in data}
            print(f"📂 {len(existing_reels)} reels déjà connus dans {json_path}")
        except Exception as e:
            print(f"⚠️ Erreur lors de la lecture de {json_path}: {e}")

    with sync_playwright() as p:
        print(f"🦊 Lancement de Firefox (Profil : {user_data_dir})...")
        try:
            context = p.firefox.launch_persistent_context(
                user_data_dir=user_data_dir,
                headless=True,
                viewport={'width': 414, 'height': 896},
                user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)'
            )
        except Exception as e:
            print(f"❌ Erreur lors du lancement de Firefox: {e}")
            print("👉 Assure-toi que Firefox est fermé et que 'playwright install firefox' a été exécuté.")
            return

        page = context.pages[0]
        url = f"https://www.instagram.com/{username}/reels/"
        print(f"🚀 Navigation vers {url}...")
        
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            # Attendre un peu pour le rendu initial des reels
            time.sleep(5)
        except Exception as e:
            print(f"❌ Erreur de navigation: {e}")
            context.close()
            return

        reels = existing_reels.copy()
        stagnant_count = 0
        max_stagnant = 12 # Plus de patience pour le scroll
        
        print(f"📸 Collecte en cours pour @{username} (Stop à {max_reels} ou fin de page)...")
        
        try:
            while len(reels) < max_reels and stagnant_count < max_stagnant:
                # Extraire les liens des reels
                new_links = page.evaluate("""
                    () => Array.from(document.querySelectorAll('a[href*="/reel/"]'))
                        .map(a => a.href)
                        .filter(href => href.includes('/reel/'))
                """)
                
                found_new_in_scroll = False
                for link in new_links:
                    # Extraire le shortcode : /reel/SHORTCODE/
                    parts = link.strip('/').split('/')
                    if 'reel' in parts:
                        idx = parts.index('reel')
                        if idx + 1 < len(parts):
                            shortcode = parts[idx + 1]
                            if shortcode not in reels:
                                reels[shortcode] = {
                                    "shortcode": shortcode,
                                    "url": f"https://www.instagram.com/reel/{shortcode}/"
                                }
                                found_new_in_scroll = True
                
                if found_new_in_scroll:
                    stagnant_count = 0
                    print(f"🎥 Total : {len(reels)} (+{len(reels) - len(existing_reels)} nouveaux)")
                else:
                    stagnant_count += 1
                
                # Défilement progressif
                page.evaluate("window.scrollBy(0, window.innerHeight * 0.8)")
                time.sleep(2.5)
        except KeyboardInterrupt:
            print("\n🛑 Interruption par l'utilisateur. Sauvegarde en cours...")
        except Exception as e:
            print(f"\n⚠️ Erreur pendant le scroll: {e}")
            
        context.close()
        
    # Sauvegarder les résultats
    # On trie par shortcode ou on garde l'ordre de découverte
    with open(json_path, 'w') as f:
        json.dump(list(reels.values()), f, indent=4)
        
    print(f"✅ Terminé : {len(reels)} reels indexés dans {json_path}")
