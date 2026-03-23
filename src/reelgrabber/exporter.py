import os
import json
import csv

def export_to_csv(username, data_dir=None, export_dir=None, last=None, first=None):
    """Export indexed reels to a CSV file with optional --last/--first filtering."""
    if not data_dir:
        data_dir = os.path.join("data", username)
    if not export_dir:
        export_dir = "exports"

    os.makedirs(export_dir, exist_ok=True)
    json_path = os.path.join(data_dir, "reels.json")

    if not os.path.exists(json_path):
        print(f"  Error: {json_path} not found. Run --collect first.")
        return

    with open(json_path, 'r') as f:
        reels = json.load(f)

    if not reels:
        print(f"  No reels found for @{username}")
        return

    # Apply filters
    if last:
        print(f"  Selecting last {last} reels for export.")
        reels = reels[-last:]
    elif first:
        print(f"  Selecting first {first} reels for export.")
        reels = reels[:first]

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
        print(f"  CSV exported: {csv_file} ({len(reels)} reels)")
    except Exception as e:
        print(f"  Error exporting CSV: {e}")
