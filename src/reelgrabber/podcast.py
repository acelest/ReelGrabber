import os
import subprocess
import json
from PIL import Image, ImageDraw, ImageFont

import platform
from reelgrabber.deps import check_ffmpeg


def _open_folder(path):
    """Open folder in system file manager."""
    try:
        if platform.system() == "Darwin":
            subprocess.Popen(["open", path])
        elif platform.system() == "Windows":
            subprocess.Popen(["explorer", os.path.abspath(path)])
        else:
            subprocess.Popen(["xdg-open", path])
    except Exception:
        pass

def apply_branding(image_path, output_path):
    """Overlay a ReelGrabber badge on the profile picture. Uses assets/badge.png if present."""
    try:
        img = Image.open(image_path).convert("RGBA")
        size = min(img.size)
        img = img.crop((0, 0, size, size))
        # Upscale to at least 500x500 for music players (Apple Music, Lollypop)
        if size < 500:
            img = img.resize((500, 500), Image.Resampling.LANCZOS)
            size = 500

        # Proportional placement — no hardcoded pixel values
        ECHELLE_BADGE = 0.15   # badge = 15% of image width
        MARGE_POURCENT = 0.04  # 4% margin from edges

        padding_x = int(size * MARGE_POURCENT)
        padding_y = int(size * MARGE_POURCENT)

        custom_badge_path = os.path.join("assets", "badge.png")
        if os.path.exists(custom_badge_path):
            try:
                badge = Image.open(custom_badge_path).convert("RGBA")
                new_w = int(size * ECHELLE_BADGE)
                ratio = badge.width / badge.height
                new_h = int(new_w / ratio)
                badge = badge.resize((new_w, new_h), Image.Resampling.LANCZOS)
                pos_x = size - new_w - padding_x
                pos_y = padding_y
                img.paste(badge, (pos_x, pos_y), badge)
                img.convert("RGB").save(output_path, "JPEG", quality=95)
                return True
            except Exception as be:
                print(f"  Warning: could not load custom badge: {be}")

        # Fallback: draw proportional pill badge
        draw = ImageDraw.Draw(img, "RGBA")
        label = "● ReelGrabber"
        pill_w = int(size * ECHELLE_BADGE * 1.6)  # wider than icon-only
        pill_h = int(size * ECHELLE_BADGE * 0.45)
        pos_x = size - pill_w - padding_x
        pos_y = padding_y
        radius = int(pill_h * 0.35)

        draw.rounded_rectangle(
            [pos_x, pos_y, pos_x + pill_w, pos_y + pill_h],
            radius=radius,
            fill=(0, 0, 0, 140)
        )
        font_size = max(12, int(pill_h * 0.55))
        try:
            font = ImageFont.load_default(size=font_size)
            bbox = font.getbbox(label)
            text_w = bbox[2] - bbox[0]
            text_h = bbox[3] - bbox[1]
        except Exception:
            font = ImageFont.load_default()
            text_w, text_h = pill_w - 16, pill_h - 8
        tx = pos_x + (pill_w - text_w) // 2
        ty = pos_y + (pill_h - text_h) // 2
        draw.text((tx, ty), label, fill=(255, 255, 255, 255), font=font)

        img.convert("RGB").save(output_path, "JPEG", quality=95)
        return True
    except Exception as e:
        print(f"  Warning: branding failed: {e}")
        return False

def build_podcast(username, videos_dir=None, audio_dir=None, split=False, custom_cover=None,
                   custom_title=None, custom_artist=None, custom_album=None):
    """Convert .mp4 videos to MP3. Medley mode (single file) or split mode (individual files)."""
    from reelgrabber.telemetry import capture  # noqa: PLC0415

    # Check ffmpeg is available
    if not check_ffmpeg():
        return

    if not videos_dir:
        videos_dir = os.path.join("videos", username)
    if not audio_dir:
        audio_dir = os.path.join("data", username, "audio")

    os.makedirs(audio_dir, exist_ok=True)

    from reelgrabber.license import is_pro  # noqa: PLC0415
    IS_PRO = is_pro()

    if not os.path.exists(videos_dir):
        print(f"  Error: video folder {videos_dir} not found.")
        return

    print(f"  Converting videos for @{username} to audio...")
    mp3_files = []
    video_files = sorted(f for f in os.listdir(videos_dir) if f.endswith(".mp4"))

    for vf in video_files:
        basename = os.path.splitext(vf)[0]
        mp3_name = f"{basename}.mp3"
        mp3_path = os.path.join(audio_dir, mp3_name)
        video_path = os.path.join(videos_dir, vf)

        if not os.path.exists(mp3_path):
            print(f"  Converting {vf}...", end=" ", flush=True)
            cmd = [
                "ffmpeg", "-i", video_path,
                "-q:a", "0", "-map", "a",
                mp3_path, "-y", "-loglevel", "error"
            ]
            try:
                subprocess.run(cmd, check=True)
                print("done")
            except Exception as e:
                print(f"error: {e}")
                continue

        mp3_files.append(mp3_path)

    if not mp3_files:
        print("  No audio files to process.")
        return

    print(f"  {len(mp3_files)} MP3(s) ready in {audio_dir}/")

    # --- Resolve metadata (auto for everyone, custom overrides for PRO) ---
    profile_pic = os.path.join("data", username, "profile.jpg")
    metadata_path = os.path.join("data", username, "metadata.json")

    full_name = username
    if os.path.exists(metadata_path):
        try:
            with open(metadata_path, 'r') as f:
                meta = json.load(f)
                full_name = meta.get("full_name") or username
        except Exception:
            pass

    # Split mode = PRO only
    if split and not IS_PRO:
        print("  🔒 FREE plan: split mode is PRO-only. Building medley instead.")
        print("  💳 Upgrade (€5): https://reelgrabber.gumroad.com/l/reelgrabber-pro")
        split = False

    # Custom metadata/cover = PRO only
    if not IS_PRO and (custom_title or custom_artist or custom_album or custom_cover):
        print("  🔒 FREE plan: custom metadata & cover require PRO.")
        print("  Using auto metadata from creator profile instead.")
        print("  💳 Upgrade (€5): https://reelgrabber.gumroad.com/l/reelgrabber-pro")
        custom_title = custom_artist = custom_album = custom_cover = None

    # --- Cover: profile pic + badge (auto), or custom cover + badge (PRO) ---
    cover_final = None
    if custom_cover and os.path.exists(custom_cover):
        cover_final = os.path.join(audio_dir, "cover_final.jpg")
        apply_branding(custom_cover, cover_final)
    elif os.path.exists(profile_pic):
        cover_final = os.path.join(audio_dir, "cover_final.jpg")
        apply_branding(profile_pic, cover_final)

    # --- Metadata values (clean auto for FREE, custom for PRO) ---
    tag_title = custom_title or f"{full_name} - Reels"
    tag_artist = custom_artist or full_name
    tag_album = custom_album or f"{full_name} Reels"

    # --- Tag individual MP3s with Apple Music-style metadata + clean names ---
    print(f"  Tagging MP3s (artist: {tag_artist})...")
    total = len(mp3_files)
    renamed_mp3s = []
    for idx, mp3_path in enumerate(mp3_files):
        if not os.path.exists(mp3_path):
            continue
        track_num = idx + 1
        track_title = f"Reel {track_num:02d}"
        # Rename to clean Apple Music-style filename
        clean_name = f"{username} - Reel {track_num:02d}.mp3"
        clean_path = os.path.join(audio_dir, clean_name)
        tag_args = [
            "-metadata", f"title={track_title}",
            "-metadata", f"artist={tag_artist}",
            "-metadata", f"album_artist={tag_artist}",
            "-metadata", f"album={tag_album}",
            "-metadata", f"track={track_num}/{total}",
            "-metadata", "comment=Generated by ReelGrabber",
        ]
        if cover_final and os.path.exists(cover_final):
            cmd = [
                "ffmpeg", "-i", mp3_path, "-i", cover_final,
                "-map", "0:a", "-map", "1:0",
                "-c:a", "copy", "-id3v2_version", "3",
                "-disposition:v:0", "attached_pic",
                *tag_args,
                "-metadata:s:v", "title=Album cover",
                "-metadata:s:v", "comment=Cover (front)",
                clean_path, "-y", "-loglevel", "error"
            ]
        else:
            cmd = [
                "ffmpeg", "-i", mp3_path,
                "-c:a", "copy", "-id3v2_version", "3",
                *tag_args,
                clean_path, "-y", "-loglevel", "error"
            ]
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            # Remove old shortcode-named file if renamed successfully
            if clean_path != mp3_path and os.path.exists(clean_path):
                os.remove(mp3_path)
            renamed_mp3s.append(clean_path)
        except Exception:
            renamed_mp3s.append(mp3_path)
    mp3_files = renamed_mp3s

    if split:
        print(f"  Album mode: {len(mp3_files)} tagged MP3s in {audio_dir}/")
        _open_folder(audio_dir)
        return

    # --- Merge all MP3s into one medley with crossfade ---
    print(f"  Merging {len(mp3_files)} files into podcast (2s crossfade)...")
    podcast_file = os.path.join("data", username, f"{username}_medley.mp3")

    FADE = 2  # seconds crossfade between tracks

    try:
        if len(mp3_files) == 1:
            # Single file — just copy
            import shutil
            shutil.copy2(mp3_files[0], podcast_file)
        else:
            # Build acrossfade filter chain dynamically
            # [0][1]acrossfade=d=2[xf01];[xf01][2]acrossfade=d=2[xf12];...
            inputs = []
            for f in mp3_files:
                inputs += ["-i", f]

            filters = []
            for i in range(len(mp3_files) - 1):
                in_a = f"[xf{i-1}{i}]" if i > 0 else f"[{i}]"
                in_b = f"[{i+1}]"
                out = f"[xf{i}{i+1}]" if i < len(mp3_files) - 2 else ""
                filters.append(f"{in_a}{in_b}acrossfade=d={FADE}:c1=tri:c2=tri{out}")

            filter_complex = ";".join(filters)
            fade_cmd = [
                "ffmpeg", *inputs,
                "-filter_complex", filter_complex,
                "-q:a", "2",
                podcast_file, "-y", "-loglevel", "error"
            ]
            result = subprocess.run(fade_cmd, check=False, capture_output=True, text=True)
            if result.returncode != 0:
                raise Exception(result.stderr)

        print(f"  Podcast created: {podcast_file}")
    except Exception as e:
        print(f"  Crossfade failed, falling back to plain concat... ({e})")
        list_file_path = os.path.join(audio_dir, "playlist.txt")
        with open(list_file_path, 'w') as f:
            for mp3 in mp3_files:
                f.write(f"file '{os.path.abspath(mp3)}'\n")
        try:
            subprocess.run([
                "ffmpeg", "-f", "concat", "-safe", "0",
                "-i", list_file_path,
                "-acodec", "libmp3lame", "-ab", "192k",
                podcast_file, "-y", "-loglevel", "error"
            ], check=True)
            print(f"  Podcast created (no crossfade): {podcast_file}")
        except Exception as e2:
            print(f"  Error: {e2}")
            return

    # Embed cover + ID3 tags on the medley file
    if os.path.exists(podcast_file) and cover_final:
        print(f"  Embedding cover art and metadata on medley...")
        temp_file = podcast_file.replace(".mp3", "_tagged.mp3")
        medley_title = custom_title or f"{full_name} - Medley"
        tag_cmd = [
            "ffmpeg", "-i", podcast_file, "-i", cover_final,
            "-map", "0:0", "-map", "1:0",
            "-c", "copy", "-id3v2_version", "3",
            "-disposition:v:0", "attached_pic",
            "-metadata", f"title={medley_title}",
            "-metadata", f"artist={tag_artist}",
            "-metadata", f"album_artist={tag_artist}",
            "-metadata", f"album={tag_album}",
            "-metadata", "genre=Podcast",
            "-metadata", "comment=Generated by ReelGrabber",
            "-metadata:s:v", "title=Album cover",
            "-metadata:s:v", "comment=Cover (front)",
            temp_file, "-y", "-loglevel", "error"
        ]
        try:
            subprocess.run(tag_cmd, check=True)
            os.replace(temp_file, podcast_file)
            print(f"  Done: {podcast_file}")
        except Exception as e:
            print(f"  Warning: tagging failed: {e}")
            if os.path.exists(temp_file):
                os.remove(temp_file)

    # FREE: delete individual MP3s — medley only
    if not IS_PRO:
        for f in mp3_files:
            if os.path.exists(f):
                os.remove(f)
        playlist = os.path.join(audio_dir, "playlist.txt")
        if os.path.exists(playlist):
            os.remove(playlist)

    capture("cli_podcast_built", {
        "tier": "pro" if IS_PRO else "free",
        "mode": "split" if split else "medley",
        "reels_count": len(mp3_files),
    })

    # Open the output folder so user can grab the file
    output_dir = os.path.dirname(podcast_file)
    _open_folder(output_dir)
    print(f"  ✅ Podcast ready: {podcast_file}")
