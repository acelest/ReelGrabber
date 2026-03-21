import os
import json
import csv

def export_to_csv(username, data_dir=None, export_dir=None):
    """
    Exporte les reels indexés vers un fichier CSV.
    """
    if not data_dir:
        data_dir = os.path.join("data", username)
    if not export_dir:
        export_dir = "exports"
    
    os.makedirs(export_dir, exist_ok=True)
    json_path = os.path.join(data_dir, "reels.json")
    
    if not os.path.exists(json_path):
        print(f"❌ Erreur : Fichier {json_path} introuvable. Lance d'abord la collecte (--collect).")
        return

    with open(json_path, 'r') as f:
        reels = json.load(f)

    if not reels:
        print(f"⚠️ Aucun reel trouvé pour @{username}")
        return

    csv_file = os.path.join(export_dir, f"{username}_reels.csv")
    
    # Headers
    headers = ["shortcode", "url"]
    
    try:
        with open(csv_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            for reel in reels:
                writer.writerow({
                    "shortcode": reel.get("shortcode", ""),
                    "url": reel.get("url", "")
                })
        print(f"✅ Export CSV réussi : {csv_file}")
    except Exception as e:
        print(f"❌ Erreur lors de l'export CSV: {e}")
