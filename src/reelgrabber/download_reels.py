import os, json, subprocess

TARGET = "leoballar"
JSON_PATH = f"liens_reels/{TARGET}_links.json"
REELS_DIR = 'reels'

os.makedirs(REELS_DIR, exist_ok=True)

def load_links():
    if not os.path.exists(JSON_PATH):
        print(f"❌ Erreur : Fichier {JSON_PATH} introuvable. Lance d'abord 'scraper.py'.")
        return []
    with open(JSON_PATH, 'r') as f:
        return json.load(f)

def is_duplicate(short_id, existing_files):
    return any(short_id in f for f in existing_files)

def main():
    links = load_links()
    if not links:
        return

    print(f"🎯 Total de {len(links)} links dans le JSON.")
    print("📥 Vérification des doublons dans 'reels/'...")
    
    existing_files = os.listdir(REELS_DIR)
    to_download = []
    
    for url in links:
        short_id = url.strip('/').split('/')[-1]
        if not is_duplicate(short_id, existing_files):
            to_download.append(url)
            
    print(f"✅ {len(links) - len(to_download)} déjà présents.")
    print(f"🚀 {len(to_download)} nouveaux à télécharger.")
    print("-" * 30)

    for i, url in enumerate(to_download):
        short_id = url.strip('/').split('/')[-1]
        print(f"[{i+1}/{len(to_download)}] 📥 {short_id} ... ", end="", flush=True)
        
        # Format de sortie : TARGET_r[ID]_SHORTCODE.ext
        out_template = f"{REELS_DIR}/{TARGET}_r%(autonumber)03d_{short_id}.%(ext)s"
        
        cmd = [
            "/home/acelestdev/insta_backup/venv/bin/yt-dlp",
            "--cookies-from-browser", "firefox",
            url,
            "-o", out_template,
            "--quiet", "--no-warnings"
        ]
        
        try:
            subprocess.run(cmd, check=False)
            print("✅")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    print("\n✨ Téléchargement terminé !")

if __name__ == "__main__":
    main()
