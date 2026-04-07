import os
import json
import subprocess
import time

from reelgrabber.deps import check_ytdlp

def _resolve_cookies(browser, root_dir=None):
    """Resolve cookie args for yt-dlp once (not per-reel).
    Returns a list of CLI args like ['--cookies', path] or ['--cookies-from-browser', browser].
    Also handles stale cookie refresh (>24h)."""
    if root_dir is None:
        root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    cookies_file = os.path.join(root_dir, "config", "instagram_cookies.txt")

    # Re-export if cookie file is stale (>24h) or missing
    if os.path.exists(cookies_file):
        age_hours = (time.time() - os.path.getmtime(cookies_file)) / 3600
        if age_hours > 24:
            print("  Cookie file is older than 24h, refreshing...")
            _try_refresh_cookies(browser, cookies_file)
    else:
        _try_refresh_cookies(browser, cookies_file)

    if os.path.exists(cookies_file):
        return ["--cookies", cookies_file]
    return ["--cookies-from-browser", browser]

def _try_refresh_cookies(browser, cookies_file):
    """Try to re-export system cookies to Netscape format."""
    try:
        from reelgrabber.auth import export_system_cookies_netscape
        export_system_cookies_netscape(browser, cookies_file)
    except Exception:
        pass

def download_reels(username, data_dir=None, reels_dir=None, last=None, first=None, browser="firefox"):
    """Download .mp4 videos for a given username based on the indexed reels.json."""
    from reelgrabber.telemetry import capture  # noqa: PLC0415

    # Check yt-dlp is available
    if not check_ytdlp():
        return

    if not data_dir:
        data_dir = os.path.join("data", username)
    if not reels_dir:
        reels_dir = os.path.join("videos", username)

    os.makedirs(reels_dir, exist_ok=True)
    json_path = os.path.join(data_dir, "reels.json")
    
    if not os.path.exists(json_path):
        print(f"  ❌ No reels index found. Run --collect first.")
        return

    with open(json_path, 'r') as f:
        reels = json.load(f)

    if not reels:
        print(f"  ⚠️  No reels found. Run --collect first.")
        return

    from reelgrabber.license import is_pro  # noqa: PLC0415
    IS_PRO = is_pro()

    if last:
        print(f"  🎯 Selecting last {last} reels (most recent).")
        reels = reels[:last]
    elif first:
        print(f"  🎯 Selecting first {first} reels (oldest).")
        reels = reels[-first:]
    elif not IS_PRO and len(reels) > 15:
        print(f"  🔒 FREE plan: auto-selecting last 15 reels (of {len(reels)} collected).")
        reels = reels[:15]

    print(f"  📋 {len(reels)} reels selected.")
    existing_files = os.listdir(reels_dir)
    to_download = []

    for item in reels:
        shortcode = item['shortcode']
        if not any(shortcode in f for f in existing_files):
            to_download.append(item)

    print(f"  ✅ {len(reels) - len(to_download)} already downloaded, ⬇️  {len(to_download)} to fetch.")

    # Multi-creator limit (FREE = 1)
    if not IS_PRO:
        root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        data_parent = os.path.join(root_dir, "data")
        if os.path.exists(data_parent):
            existing_creators = [d for d in os.listdir(data_parent) if os.path.isdir(os.path.join(data_parent, d))]
            if len(existing_creators) > 1 or (len(existing_creators) == 1 and username not in existing_creators):
                print(f"  🔒 FREE plan: 1 creator max (you already have: {existing_creators}).")
                print("  💳 Upgrade to PRO (€5): https://reelgrabber.gumroad.com/l/reelgrabber-pro")
                print("  Activate: ./reelgrabber --activate YOUR-LICENSE-KEY")
                capture("cli_free_limit_hit", {"reason": "creator_limit", "tier": "free"})
                return

    # Reels limit (FREE = 15)
    if not IS_PRO and len(reels) > 15:
        print(f"  🔒 FREE plan: 15 reels max.")
        print("  💳 Upgrade to PRO (€5): https://reelgrabber.gumroad.com/l/reelgrabber-pro")
        print("  Activate: ./reelgrabber --activate YOUR-LICENSE-KEY")
        capture("cli_free_limit_hit", {"reason": "reel_limit", "tier": "free", "reels_collected": len(reels)})
        to_download = to_download[:max(0, 15 - (len(reels) - len(to_download)))]
        if not to_download:
            print("  ✅ FREE limit reached — nothing new to download.")
            return

    # Resolve cookies once before the loop
    cookie_args = _resolve_cookies(browser)

    succeeded = 0
    failed = 0
    for i, item in enumerate(to_download):
        shortcode = item['shortcode']
        url = item['url']
        print(f"  [{i+1}/{len(to_download)}] {shortcode} ... ", end="", flush=True)

        out_template = os.path.join(reels_dir, f"{username}_{shortcode}.%(ext)s")

        cmd = [
            "yt-dlp",
            *cookie_args,
            url,
            "-o", out_template,
            "--quiet", "--no-warnings",
            "--merge-output-format", "mp4"
        ]

        try:
            result = subprocess.run(cmd, check=False, capture_output=True, text=True)
            if result.returncode == 0:
                print("✅")
                succeeded += 1
            else:
                failed += 1
                stderr = result.stderr.strip()
                if "login" in stderr.lower() or "cookie" in stderr.lower() or "403" in stderr:
                    print("❌ auth error (session may have expired)")
                else:
                    print(f"❌ failed (exit {result.returncode})")
        except Exception as e:
            print(f"❌ error: {e}")
            failed += 1

    print(f"\n  🎉 Done: {succeeded} downloaded, {failed} failed.")
    print(f"  📂 Videos: {reels_dir}/")
    if failed > 0:
        print("  💡 Tip: session may have expired. Re-login in your browser, then: ./reelgrabber --login")

    # Auto-open the videos folder so the user can review/delete reels before podcast build
    if succeeded > 0:
        _open_folder(reels_dir)


def download_single_reel(username, url, reels_dir=None, browser="firefox"):
    """Download a single reel by direct URL, bypassing reels.json."""
    if not check_ytdlp():
        return

    if not reels_dir:
        reels_dir = os.path.join("videos", username)
    os.makedirs(reels_dir, exist_ok=True)

    # Extract shortcode from /p/<code>/ or /reel/<code>/
    import re
    match = re.search(r'/(?:p|reel)/([A-Za-z0-9_-]+)', url)
    if not match:
        print(f"  ❌ Could not extract shortcode from URL: {url}")
        return
    shortcode = match.group(1)

    existing = os.listdir(reels_dir)
    if any(shortcode in f for f in existing):
        print(f"  ✅ Already downloaded: {shortcode}")
        return

    cookie_args = _resolve_cookies(browser)
    out_template = os.path.join(reels_dir, f"{username}_{shortcode}.%(ext)s")
    cmd = [
        "yt-dlp",
        *cookie_args,
        url,
        "-o", out_template,
        "--quiet", "--no-warnings",
        "--merge-output-format", "mp4"
    ]

    print(f"  ⬇️  Downloading {shortcode} ... ", end="", flush=True)
    try:
        result = subprocess.run(cmd, check=False, capture_output=True, text=True)
        if result.returncode == 0:
            print("✅")
            _open_folder(reels_dir)
        else:
            stderr = result.stderr.strip()
            if "login" in stderr.lower() or "cookie" in stderr.lower() or "403" in stderr:
                print("❌ auth error (session may have expired)")
            else:
                print(f"❌ failed (exit {result.returncode})")
    except Exception as e:
        print(f"❌ error: {e}")


def _open_folder(path):
    """Open a folder in the system file manager (Linux, macOS, Windows)."""
    import platform
    system = platform.system()
    try:
        if system == "Darwin":
            subprocess.Popen(["open", path])
        elif system == "Windows":
            subprocess.Popen(["explorer", os.path.abspath(path)])
        else:
            subprocess.Popen(["xdg-open", path])
    except Exception:
        pass
