import os
import json
import re
import subprocess
import time
from datetime import datetime, timezone

from reelgrabber.deps import check_ytdlp

_SHORTCODE_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
_INSTAGRAM_EPOCH_MS = 1314220021721
MAX_FAILURES_IN_A_ROW = 3


def reel_id(shortcode):
    """Numeric Instagram media ID encoded in a shortcode. Newer reels have bigger IDs."""
    n = 0
    for char in shortcode[:11]:
        n = n * 64 + _SHORTCODE_ALPHABET.index(char)
    return n


def reel_date(shortcode):
    """Publication day (UTC) as YYYY-MM-DD, read from the shortcode: no network needed."""
    ms = (reel_id(shortcode) >> 23) + _INSTAGRAM_EPOCH_MS
    return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%d")


def number_reels(reels):
    """Sort newest first and number them: 001 is always the most recent reel."""
    unique = {item["shortcode"]: item for item in reels}
    ordered = sorted(unique.values(), key=lambda item: reel_id(item["shortcode"]), reverse=True)
    return [{**item, "number": i} for i, item in enumerate(ordered, 1)]


def reel_stem(username, item):
    """File name without extension: 001_2026-09-21_username_SHORTCODE."""
    return f"{item['number']:03d}_{reel_date(item['shortcode'])}_{username}_{item['shortcode']}"


def rename_existing(username, reels, reels_dir):
    """Give files already on disk their current number (new reels shift the others)."""
    files = os.listdir(reels_dir)
    renamed = 0
    for item in reels:
        # Also matches yt-dlp partial files, so an interrupted download can resume
        pattern = re.compile(rf"^(?:\d+_\d{{4}}-\d{{2}}-\d{{2}}_)?{re.escape(username)}_{re.escape(item['shortcode'])}(\..+)$")
        for name in files:
            match = pattern.match(name)
            if not match:
                continue
            target = reel_stem(username, item) + match.group(1)
            if name != target and not os.path.exists(os.path.join(reels_dir, target)):
                os.rename(os.path.join(reels_dir, name), os.path.join(reels_dir, target))
                renamed += 1
    return renamed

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

def download_reels(username, data_dir=None, reels_dir=None, last=None, first=None, browser="firefox",
                   batch=None, pause=0):
    """Download .mp4 videos for a given username based on the indexed reels.json, newest first.
    batch: stop after N new videos (run again for the next ones). pause: seconds between two videos."""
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

    reels = number_reels(reels)
    renamed = rename_existing(username, reels, reels_dir)
    if renamed:
        print(f"  🔢 {renamed} files renumbered.")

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
    # Only a finished .mp4 counts: a partial file left by a lost connection is resumed
    existing_files = set(os.listdir(reels_dir))
    to_download = [item for item in reels if f"{reel_stem(username, item)}.mp4" not in existing_files]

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

    remaining = len(to_download)
    if batch and remaining > batch:
        to_download = to_download[:batch]
        print(f"  📦 Batch of {batch}: {to_download[0]['number']:03d} to {to_download[-1]['number']:03d}.")
    if not to_download:
        print("  ✅ Everything is already downloaded.")
        return

    # Resolve cookies once before the loop
    cookie_args = _resolve_cookies(browser)

    succeeded = 0
    failed = 0
    failures_in_a_row = 0
    for i, item in enumerate(to_download):
        if i and pause:
            time.sleep(pause)
        url = item['url']
        stem = reel_stem(username, item)
        print(f"  [{i+1}/{len(to_download)}] {stem} ... ", end="", flush=True)

        out_template = os.path.join(reels_dir, f"{stem}.%(ext)s")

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
                failures_in_a_row = 0
            else:
                failed += 1
                failures_in_a_row += 1
                stderr = result.stderr.strip()
                if "login" in stderr.lower() or "cookie" in stderr.lower() or "403" in stderr:
                    print("❌ auth error (session may have expired)")
                else:
                    print(f"❌ failed (exit {result.returncode})")
        except Exception as e:
            print(f"❌ error: {e}")
            failed += 1
            failures_in_a_row += 1

        if failures_in_a_row >= MAX_FAILURES_IN_A_ROW:
            print(f"  ⏸️  {MAX_FAILURES_IN_A_ROW} failures in a row: stopping (connection, session or Instagram limit).")
            break

    print(f"\n  🎉 Done: {succeeded} downloaded, {failed} failed, {remaining - succeeded} left.")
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
