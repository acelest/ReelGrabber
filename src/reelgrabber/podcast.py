import os
import subprocess
import json

def build_podcast(username, videos_dir=None, audio_dir=None):
    """
    Convertit les vidéos (.mp4) d'un utilisateur en MP3 et les concatène en un seul fichier podcast.
    """
    if not videos_dir:
        videos_dir = os.path.join("videos", username)
    if not audio_dir:
        audio_dir = os.path.join("data", username, "audio")
    
    os.makedirs(audio_dir, exist_ok=True)
    
    # Check for PRO status (hardcoded for now as per user request)
    IS_PRO = os.getenv("REELGRABBER_PRO") == "1"
    
    if not IS_PRO:
        print("⚠️  Mode PRO REQUIS pour créer un podcast complet.")
        print("👉 Passe en PRO (€5) pour débloquer la conversion MP3 + Merge !")
        return

    if not os.path.exists(videos_dir):
        print(f"❌ Erreur : Dossier vidéo {videos_dir} introuvable.")
        return

    # 1. Convertir les nouveaux fichiers en MP3
    print(f"🎵 1. Conversion des vidéos de @{username} en audio...")
    mp3_files = []
    video_files = [f for f in os.listdir(videos_dir) if f.endswith(".mp4")]
    video_files.sort() # Tri alphabétique (pour garder un semblant d'ordre)

    for vf in video_files:
        basename = os.path.splitext(vf)[0]
        mp3_name = f"{basename}.mp3"
        mp3_path = os.path.join(audio_dir, mp3_name)
        video_path = os.path.join(videos_dir, vf)

        if not os.path.exists(mp3_path):
            print(f"🎧 Conversion {vf} -> {mp3_name}...")
            # Commande ffmpeg pour extraire l'audio
            cmd = [
                "ffmpeg", "-i", video_path,
                "-q:a", "0", "-map", "a",
                mp3_path, "-y", "-loglevel", "error"
            ]
            try:
                subprocess.run(cmd, check=True)
            except Exception as e:
                print(f"❌ Erreur conversion {vf}: {e}")
                continue
        
        mp3_files.append(mp3_path)

    if not mp3_files:
        print("⚠️ Aucun fichier audio à traiter.")
        return

    # 2. Rebuild du podcast complet (Concaténation)
    print(f"📦 2. Assemblage du podcast final pour @{username}...")
    podcast_file = os.path.join("data", username, "podcast.mp3")
    
    # Créer un fichier de liste pour ffmpeg concat
    list_file_path = os.path.join(audio_dir, "playlist.txt")
    with open(list_file_path, 'w') as f:
        for mp3 in mp3_files:
            # ffmpeg a besoin de chemins absolus ou relatifs au fichier de liste
            abs_path = os.path.abspath(mp3)
            f.write(f"file '{abs_path}'\n")

    # Commande concat
    # On force le ré-encodage pour éviter les problèmes de bitrate/sample rate différents
    concat_cmd = [
        "ffmpeg", "-f", "concat", "-safe", "0",
        "-i", list_file_path,
        "-c", "copy", podcast_file, "-y", "-loglevel", "error"
    ]
    
    try:
        subprocess.run(concat_cmd, check=True)
        print(f"✅ Podcast généré : {podcast_file}")
        print(f"👉 Tu peux maintenant le transférer sur ton téléphone ou l'écouter offline.")
    except Exception as e:
        print(f"❌ Erreur lors de la création du podcast: {e}")
        print("👉 Tentative avec ré-encodage (plus lent mais plus sûr)...")
        # Si le simple copy échoue (bitrates différents), on ré-encode
        reencode_cmd = [
            "ffmpeg", "-f", "concat", "-safe", "0",
            "-i", list_file_path,
            "-acodec", "libmp3lame", "-ab", "128k",
            podcast_file, "-y", "-loglevel", "error"
        ]
        try:
            subprocess.run(reencode_cmd, check=True)
            print(f"✅ Podcast généré (avec ré-encodage) : {podcast_file}")
        except Exception as e2:
            print(f"❌ Erreur critique : {e2}")
