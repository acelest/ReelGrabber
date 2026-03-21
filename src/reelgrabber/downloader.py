import os
import json
import subprocess

def download_reels(username, data_dir=None, reels_dir=None, last=None, first=None):
    """
    Télécharge les vidéos (.mp4) pour un utilisateur donné.
    """
    if not data_dir:
        data_dir = os.path.join("data", username)
    if not reels_dir:
        reels_dir = os.path.join("videos", username)
    
    os.makedirs(reels_dir, exist_ok=True)
    json_path = os.path.join(data_dir, "reels.json")
    
    if not os.path.exists(json_path):
        print(f"❌ Erreur : Fichier {json_path} introuvable. Lance d'abord la collecte (--collect).")
        return

    with open(json_path, 'r') as f:
        reels = json.load(f)

    if not reels:
        print(f"⚠️ Aucun reel trouvé dans {json_path}")
        return

    # Slicing selection
    if last:
        print(f"✂️ Limite aux {last} derniers reels.")
        reels = reels[-last:]
    elif first:
        print(f"✂️ Limite aux {first} premiers reels.")
        reels = reels[:first]

    print(f"🎯 Total de {len(reels)} reels sélectionnés pour le téléchargement.")
    print(f"📥 Vérification des doublons dans '{reels_dir}'...")
    
    existing_files = os.listdir(reels_dir)
    to_download = []
    
    for item in reels:
        shortcode = item['shortcode']
        # Vérifier si un fichier contenant le shortcode existe déjà
        if not any(shortcode in f for f in existing_files):
            to_download.append(item)
            
    print(f"✅ {len(reels) - len(to_download)} déjà présents.")
    
    # Check for PRO status (hardcoded for now as per user request)
    IS_PRO = os.getenv("REELGRABBER_PRO") == "1"
    
    # Multi-creator limit (FREE = 1)
    if not IS_PRO:
        root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        data_parent = os.path.join(root_dir, "data")
        if os.path.exists(data_parent):
            existing_creators = [d for d in os.listdir(data_parent) if os.path.isdir(os.path.join(data_parent, d))]
            if len(existing_creators) > 1 or (len(existing_creators) == 1 and username not in existing_creators):
                print(f"⚠️  Mode FREE : Limité à 1 seul créateur (tu as déjà {existing_creators}).")
                print("👉 Passe en PRO (€5) pour débloquer les créateurs illimités !")
                return

    # Reels limit (FREE = 20)
    if not IS_PRO and len(reels) > 20:
        print(f"⚠️  Mode FREE : Limité à 20 reels (tu en as {len(reels)}).")
        print("👉 Passe en PRO (€5) pour débloquer l'illimité !")
        to_download = to_download[:max(0, 20 - (len(reels) - len(to_download)))]
        if not to_download:
            print("✨ Limite atteinte. Rien à télécharger en mode FREE.")
            return

    print(f"🚀 {len(to_download)} nouveaux à télécharger.")
    print("-" * 30)

    for i, item in enumerate(to_download):
        shortcode = item['shortcode']
        url = item['url']
        print(f"[{i+1}/{len(to_download)}] 📥 {shortcode} ... ", end="", flush=True)
        
        # Format de sortie : [username]_r[ID]_[shortcode].mp4
        # Note: autonumber est géré par yt-dlp par appel, ici on simule ou on laisse simple
        out_template = os.path.join(reels_dir, f"{username}_{shortcode}.%(ext)s")
        
        cmd = [
            "yt-dlp",
            "--cookies-from-browser", "firefox",
            url,
            "-o", out_template,
            "--quiet", "--no-warnings",
            "--merge-output-format", "mp4"
        ]
        
        try:
            subprocess.run(cmd, check=False)
            print("✅")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    print("\n✨ Téléchargement terminé !")
