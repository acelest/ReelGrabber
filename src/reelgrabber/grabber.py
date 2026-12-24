import os
import json
import time
import requests
from PIL import Image, ImageDraw, ImageFont
from reelgrabber.auth import (
    _get_profile_dir, _get_playwright_browser, _install_hint,
    export_cookies_netscape, is_logged_in, load_system_cookies,
    inject_cookies_into_context, export_system_cookies_netscape, COOKIES_PATH,
)


def _generate_fallback_cover(output_path, username):
    """Generate a branded cover when profile pic is unavailable (private/restricted).
    Solid orange background + username + ReelGrabber badge."""
    try:
        size = 720
        img = Image.new("RGB", (size, size), color=(255, 140, 0))
        draw = ImageDraw.Draw(img)

        # Username text centered
        try:
            font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
            font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
        except Exception:
            font_large = ImageFont.load_default()
            font_small = font_large

        # Draw @username centered
        text = f"@{username}"
        bbox = draw.textbbox((0, 0), text, font=font_large)
        text_w = bbox[2] - bbox[0]
        draw.text(((size - text_w) // 2, size // 2 - 30), text, fill=(255, 255, 255), font=font_large)

        # Draw "ReelGrabber" badge at bottom
        badge_text = "ReelGrabber"
        bbox2 = draw.textbbox((0, 0), badge_text, font=font_small)
        badge_w = bbox2[2] - bbox2[0]
        draw.text(((size - badge_w) // 2, size - 80), badge_text, fill=(255, 255, 255, 200), font=font_small)

        img.save(output_path, "JPEG", quality=95)
        print(f"  🎨 Generated branded cover for @{username}.")
    except Exception as e:
        print(f"  ⚠️  Could not generate fallback cover: {e}")


def _extract_shortcodes_from_api(data, result_set):
    """Recursively extract reel shortcodes from Instagram API JSON responses."""
    if isinstance(data, dict):
        # Direct shortcode field
        if 'shortcode' in data and 'video_url' in data:
            result_set.add(data['shortcode'])
        if 'code' in data and ('video_versions' in data or 'media_type' in data):
            result_set.add(data['code'])
        # Recurse into all values
        for v in data.values():
            _extract_shortcodes_from_api(v, result_set)
    elif isinstance(data, list):
        for item in data:
            _extract_shortcodes_from_api(item, result_set)


def _collect_reels_scroll_fallback(page, reels, existing_reels, max_reels):
    """Fallback: collect reels by scrolling DOM (less reliable due to headless detection)."""
    stagnant_count = 0
    max_stagnant = 30
    try:
        while len(reels) < max_reels and stagnant_count < max_stagnant:
            new_links = page.evaluate("""
                () => Array.from(document.querySelectorAll('a[href*="/reel/"]'))
                    .map(a => a.href)
                    .filter(href => href.includes('/reel/'))
            """)

            found_new = False
            for link in new_links:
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
                            found_new = True

            new_count = len(reels) - len(existing_reels)
            if found_new:
                stagnant_count = 0
                print(f"\r  📌 {len(reels)} reels found (+{new_count} new)   ", end="", flush=True)
            else:
                stagnant_count += 1
                print(f"\r  ⏳ Scrolling... {len(reels)} reels ({stagnant_count}/{max_stagnant})   ", end="", flush=True)

            page.mouse.wheel(0, 3000)
            time.sleep(3)

        print()
    except KeyboardInterrupt:
        print("\n  ⚠️  Interrupted.")
    except Exception as e:
        print(f"\n  ⚠️  Scroll error: {e}")


def fetch_profile(username, browser="firefox"):
    """Fetch profile pic + metadata for a username without scraping reels."""
    data_dir = os.path.join("data", username)
    os.makedirs(data_dir, exist_ok=True)

    root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    user_data_dir = _get_profile_dir(root_dir, browser)
    os.makedirs(user_data_dir, exist_ok=True)
    cookies_path = os.path.join(root_dir, COOKIES_PATH)

    from playwright.sync_api import sync_playwright  # noqa: PLC0415 (only needed to browse, not to download)
    with sync_playwright() as p:
        print(f"  🌐 Launching {browser.capitalize()} (profile fetch)...")
        try:
            context = _get_playwright_browser(p, browser, user_data_dir, headless=True)
        except Exception as e:
            print(f"  ❌ Error launching {browser}: {e}")
            return

        page = context.pages[0]

        _captured_hd_pic = [None]
        def _capture_profile_pic(response):
            try:
                if "web_profile_info" in response.url and response.status == 200:
                    data = response.json()
                    hd = data.get("data", {}).get("user", {}).get("profile_pic_url_hd")
                    if hd:
                        _captured_hd_pic[0] = hd
            except Exception:
                pass
        page.on("response", _capture_profile_pic)

        try:
            page.goto(f"https://www.instagram.com/{username}/reels/",
                      wait_until="domcontentloaded", timeout=60000)
            time.sleep(5)

            if not is_logged_in(page):
                sys_cookies = load_system_cookies(browser)
                if sys_cookies:
                    inject_cookies_into_context(context, sys_cookies)
                    export_system_cookies_netscape(browser, cookies_path)
                    page.reload(wait_until="domcontentloaded", timeout=60000)
                    time.sleep(5)
                if not is_logged_in(page):
                    print("  ❌ Not logged in — run ./reelgrabber --login first.")
                    context.close()
                    return

            profile_data = page.evaluate(r"""
                () => {
                    const spans = Array.from(document.querySelectorAll('header span'));
                    const fullName = spans.find(s => s.innerText && s.innerText.length > 1 && !s.innerText.includes('@'))?.innerText;
                    let profilePic = null;
                    const ogImage = document.querySelector('meta[property="og:image"]');
                    if (ogImage) profilePic = ogImage.getAttribute('content');
                    if (!profilePic) {
                        const img = document.querySelector('header img');
                        if (img) profilePic = img.src;
                    }
                    if (profilePic && profilePic.includes('/s150x150/'))
                        profilePic = profilePic.replace('/s150x150/', '/s720x720/');
                    else if (profilePic && profilePic.includes('/s320x320/'))
                        profilePic = profilePic.replace('/s320x320/', '/s720x720/');
                    return { profile_pic: profilePic, full_name: fullName || null };
                }
            """)

            metadata = {
                "username": username,
                "full_name": profile_data.get("full_name") or username,
            }
            with open(os.path.join(data_dir, "metadata.json"), 'w') as f:
                json.dump(metadata, f, indent=4)

            hd_url = _captured_hd_pic[0]
            if not hd_url:
                try:
                    hd_url = page.evaluate(r"""
                        async (username) => {
                            try {
                                const resp = await fetch('/api/v1/users/web_profile_info/?username=' + username,
                                    { headers: { 'X-IG-App-ID': '936619743392459' } });
                                const data = await resp.json();
                                return data?.data?.user?.profile_pic_url_hd || null;
                            } catch(e) { return null; }
                        }
                    """, username)
                except Exception:
                    pass
            if not hd_url:
                hd_url = profile_data.get("profile_pic")

            profile_path = os.path.join(data_dir, "profile.jpg")
            if hd_url:
                resp = requests.get(hd_url, stream=True)
                if resp.status_code == 200:
                    with open(profile_path, 'wb') as f:
                        for chunk in resp.iter_content(1024):
                            f.write(chunk)
                    print(f"  👤 Profile pic saved ({metadata['full_name']})")
                else:
                    _generate_fallback_cover(profile_path, username)
            else:
                _generate_fallback_cover(profile_path, username)

        except Exception as e:
            print(f"  ⚠️  fetch_profile error: {e}")
        finally:
            context.close()


def collect_reels(username, max_reels=500, browser="firefox"):
    """Collect reel links for a given Instagram username using a persistent browser profile."""
    from reelgrabber.telemetry import capture  # noqa: PLC0415

    data_dir = os.path.join("data", username)

    from reelgrabber.license import is_pro  # noqa: PLC0415
    IS_PRO = is_pro()

    capture("cli_collect_started", {"tier": "pro" if IS_PRO else "free", "creator": username})

    # Multi-creator limit (FREE = 1)
    if not IS_PRO:
        root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        data_parent = os.path.join(root_dir, "data")
        if os.path.exists(data_parent):
            existing_creators = [d for d in os.listdir(data_parent) if os.path.isdir(os.path.join(data_parent, d))]
            # We allow collection if we are updating an existing creator or if it's the first one
            if len(existing_creators) >= 1 and username not in existing_creators:
                print(f"  🔒 FREE plan: 1 creator max (you already have: {existing_creators}).")
                print("  💳 Upgrade to PRO (€5): https://reelgrabber.gumroad.com/l/reelgrabber-pro")
                print("  Activate: ./reelgrabber --activate YOUR-LICENSE-KEY")
                capture("cli_free_limit_hit", {"reason": "creator_limit", "tier": "free"})
                return

    os.makedirs(data_dir, exist_ok=True)
    json_path = os.path.join(data_dir, "reels.json")

    root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    user_data_dir = _get_profile_dir(root_dir, browser)
    os.makedirs(user_data_dir, exist_ok=True)
    cookies_path = os.path.join(root_dir, COOKIES_PATH)

    # Load existing reels to avoid duplicates
    existing_reels = {}
    if os.path.exists(json_path):
        try:
            with open(json_path, 'r') as f:
                data = json.load(f)
                existing_reels = {item['shortcode']: item for item in data}
            print(f"  📂 {len(existing_reels)} reels already indexed.")
        except Exception as e:
            print(f"  Warning: could not read {json_path}: {e}")

    from playwright.sync_api import sync_playwright  # noqa: PLC0415 (only needed to browse, not to download)
    with sync_playwright() as p:
        print(f"  🌐 Launching {browser.capitalize()}...")
        try:
            context = _get_playwright_browser(p, browser, user_data_dir, headless=True)
        except Exception as e:
            print(f"  ❌ Error launching {browser}: {e}")
            print(f"  {_install_hint(browser)}")
            return

        page = context.pages[0]

        # Intercept profile info from network to catch HD pic URL
        _captured_hd_pic = [None]
        def _capture_profile_pic(response):
            try:
                if "web_profile_info" in response.url and response.status == 200:
                    data = response.json()
                    hd = data.get("data", {}).get("user", {}).get("profile_pic_url_hd")
                    if hd:
                        _captured_hd_pic[0] = hd
            except Exception:
                pass
        page.on("response", _capture_profile_pic)

        url = f"https://www.instagram.com/{username}/reels/"
        print(f"  Navigating to {url}...")

        try:
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            time.sleep(5)

            # Auto-import system browser cookies if not logged in
            if not is_logged_in(page):
                print("  Not logged in. Importing cookies from your system browser...")
                sys_cookies = load_system_cookies(browser)
                if sys_cookies:
                    inject_cookies_into_context(context, sys_cookies)
                    # Also export for yt-dlp
                    export_system_cookies_netscape(browser, cookies_path)
                    page.reload(wait_until="domcontentloaded", timeout=60000)
                    time.sleep(5)

                if not is_logged_in(page):
                    print("\n  ❌ Could not log in automatically.")
                    print("  Make sure you're logged in to Instagram in your browser.")
                    print("  Or run: ./reelgrabber --login")
                    context.close()
                    return

            # Fetch profile pic & display name
            print(f"  Fetching profile info...")
            try:
                profile_data = page.evaluate(r"""
                    () => {
                        const spans = Array.from(document.querySelectorAll('header span'));
                        const fullName = spans.find(s => s.innerText && s.innerText.length > 1 && !s.innerText.includes('@'))?.innerText;

                        // Try to extract publication count from header
                        let postCount = null;
                        const headerLis = document.querySelectorAll('header li, header ul li');
                        for (const li of headerLis) {
                            const text = li.innerText || '';
                            const match = text.replace(/\u00a0/g, ' ').replace(/,/g, '').match(/^([\d\s]+)/);
                            if (match && !text.toLowerCase().includes('follow')) {
                                postCount = parseInt(match[1].replace(/\s/g, ''), 10);
                                break;
                            }
                        }

                        // Try HD profile pic from og:image meta tag first
                        let profilePic = null;
                        const ogImage = document.querySelector('meta[property="og:image"]');
                        if (ogImage) {
                            profilePic = ogImage.getAttribute('content');
                        }
                        // Fallback: header img (thumbnail)
                        if (!profilePic) {
                            const img = document.querySelector('header img');
                            if (img) profilePic = img.src;
                        }
                        // Try to get HD by removing size params from URL
                        if (profilePic && profilePic.includes('/s150x150/')) {
                            profilePic = profilePic.replace('/s150x150/', '/s720x720/');
                        } else if (profilePic && profilePic.includes('/s320x320/')) {
                            profilePic = profilePic.replace('/s320x320/', '/s720x720/');
                        }

                        return {
                            profile_pic: profilePic,
                            full_name: fullName || null,
                            post_count: postCount
                        };
                    }
                """)

                post_count = profile_data.get("post_count")
                metadata = {
                    "username": username,
                    "full_name": profile_data.get("full_name") or username,
                    "post_count": post_count
                }
                metadata_path = os.path.join(data_dir, "metadata.json")
                with open(metadata_path, 'w') as f:
                    json.dump(metadata, f, indent=4)
                if post_count:
                    print(f"  📊 {post_count} publications on profile.")

                profile_path = os.path.join(data_dir, "profile.jpg")
                print(f"  📸 Fetching HD profile picture...")

                hd_url = None

                # Method 1: Captured from network interception during navigation
                if _captured_hd_pic[0]:
                    hd_url = _captured_hd_pic[0]

                # Method 2: Explicit API call (same as Instagram HD downloaders)
                if not hd_url:
                    try:
                        api_response = page.evaluate(r"""
                            async (username) => {
                                try {
                                    const resp = await fetch('/api/v1/users/web_profile_info/?username=' + username, {
                                        headers: { 'X-IG-App-ID': '936619743392459' }
                                    });
                                    const data = await resp.json();
                                    return data?.data?.user?.profile_pic_url_hd || null;
                                } catch(e) { return null; }
                            }
                        """, username)
                        if api_response:
                            hd_url = api_response
                    except Exception:
                        pass

                # Method 3: Fallback to scraped header img
                if not hd_url:
                    hd_url = profile_data.get("profile_pic")

                if hd_url:
                    response = requests.get(hd_url, stream=True)
                    if response.status_code == 200:
                        with open(profile_path, 'wb') as f:
                            for chunk in response.iter_content(1024):
                                f.write(chunk)
                        print(f"  👤 Profile: {metadata['full_name']}")
                    else:
                        print(f"  ⚠️  Could not download profile picture.")
                        _generate_fallback_cover(profile_path, username)
                else:
                    print(f"  🔒 Profile picture unavailable (private/restricted).")
                    _generate_fallback_cover(profile_path, username)
            except Exception as e:
                print(f"  Warning: could not fetch profile info: {e}")

        except Exception as e:
            print(f"  Navigation error: {e}")
            context.close()
            return

        reels = existing_reels.copy()

        print(f"  📜 Collecting reels for @{username}...")

        # Export cookies now so we can use them for the API
        export_cookies_netscape(context, cookies_path)

        # --- Method 1: Direct API pagination (bypasses headless detection) ---
        try:
            # Get user ID from the page
            user_id = page.evaluate(r"""
                () => {
                    // Try meta tag
                    const meta = document.querySelector('meta[property="al:ios:url"]');
                    if (meta) {
                        const match = meta.getAttribute('content')?.match(/user\?id=(\d+)/);
                        if (match) return match[1];
                    }
                    // Try page source for user ID
                    const bodyText = document.body.innerHTML;
                    const idMatch = bodyText.match(/"profilePage_(\d+)"/);
                    if (idMatch) return idMatch[1];
                    // Try another pattern
                    const idMatch2 = bodyText.match(/"user_id":"(\d+)"/);
                    if (idMatch2) return idMatch2[1];
                    return null;
                }
            """)

            if not user_id:
                # Fallback: get user_id from web_profile_info API
                user_id = page.evaluate(r"""
                    async (username) => {
                        try {
                            const resp = await fetch('/api/v1/users/web_profile_info/?username=' + username, {
                                headers: { 'X-IG-App-ID': '936619743392459' }
                            });
                            const data = await resp.json();
                            return data?.data?.user?.id || null;
                        } catch(e) { return null; }
                    }
                """, username)

            if user_id:
                print(f"  🔑 User ID: {user_id} — fetching reels via API...")

                # Extract session cookies for the API request
                session = requests.Session()
                sessionid = None
                csrftoken = None

                # Method 1: Playwright context cookies (no URL filter)
                all_cookies = context.cookies()
                for c in all_cookies:
                    if "instagram" in c.get("domain", ""):
                        session.cookies.set(c["name"], c["value"], domain=".instagram.com")
                        if c["name"] == "sessionid":
                            sessionid = c["value"]
                        if c["name"] == "csrftoken":
                            csrftoken = c["value"]

                # Method 2: Read from exported Netscape cookie file
                if not sessionid and os.path.exists(cookies_path):
                    try:
                        with open(cookies_path, 'r') as cf:
                            for line in cf:
                                if line.startswith('#') or not line.strip():
                                    continue
                                parts = line.strip().split('\t')
                                if len(parts) >= 7:
                                    session.cookies.set(parts[5], parts[6], domain=".instagram.com")
                                    if parts[5] == "sessionid":
                                        sessionid = parts[6]
                                    elif parts[5] == "csrftoken":
                                        csrftoken = parts[6]
                    except Exception:
                        pass

                # Method 3: Read from Firefox persistent profile cookies.sqlite
                if not sessionid:
                    import sqlite3
                    cookies_db = os.path.join(user_data_dir, "cookies.sqlite")
                    if os.path.exists(cookies_db):
                        try:
                            # Copy db to avoid lock issues (Firefox holds a lock)
                            import shutil
                            tmp_db = cookies_db + ".tmp"
                            shutil.copy2(cookies_db, tmp_db)
                            conn = sqlite3.connect(tmp_db)
                            cursor = conn.execute(
                                "SELECT name, value FROM moz_cookies WHERE host LIKE '%instagram.com'"
                            )
                            for name, value in cursor.fetchall():
                                session.cookies.set(name, value, domain=".instagram.com")
                                if name == "sessionid":
                                    sessionid = value
                                elif name == "csrftoken":
                                    csrftoken = value
                            conn.close()
                            os.remove(tmp_db)
                        except Exception as e:
                            print(f"  ⚠️  Could not read Firefox cookies DB: {e}")

                # Method 4: Read from system Firefox (standard, Snap, Flatpak)
                if not sessionid:
                    from reelgrabber.auth import load_system_cookies
                    sys_cookies = load_system_cookies("firefox")
                    if sys_cookies:
                        for c in sys_cookies:
                            session.cookies.set(c["name"], c["value"], domain=".instagram.com")
                            if c["name"] == "sessionid":
                                sessionid = c["value"]
                            elif c["name"] == "csrftoken":
                                csrftoken = c["value"]

                if not sessionid:
                    print(f"  ⚠️  No session cookie found. Make sure you're logged into Instagram in Firefox.")
                    print(f"  ↩️  Falling back to DOM scroll...")
                    _collect_reels_scroll_fallback(page, reels, existing_reels, max_reels)
                else:
                    api_headers = {
                        "user-agent": "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0",
                        "x-ig-app-id": "936619743392459",
                        "x-csrftoken": csrftoken or "",
                        "x-requested-with": "XMLHttpRequest",
                        "referer": "https://www.instagram.com/",
                        "origin": "https://www.instagram.com",
                    }

                    max_id = None
                    page_num = 0
                    user_max = max_reels  # will be set after page 1 if more available

                    while len(reels) < user_max:
                        page_num += 1
                        form_data = {
                            "target_user_id": str(user_id),
                            "page_size": "12",
                        }
                        if max_id:
                            form_data["max_id"] = max_id

                        try:
                            resp = session.post(
                                "https://www.instagram.com/api/v1/clips/user/",
                                headers=api_headers,
                                data=form_data,
                                timeout=15,
                            )
                        except Exception as e:
                            print(f"\n  ⚠️  Network error: {e}")
                            if page_num == 1:
                                _collect_reels_scroll_fallback(page, reels, existing_reels, user_max)
                            break

                        if resp.status_code != 200:
                            print(f"\n  ⚠️  API returned HTTP {resp.status_code} on page {page_num}.")
                            if page_num == 1:
                                print(f"  ↩️  Falling back to DOM scroll...")
                                _collect_reels_scroll_fallback(page, reels, existing_reels, user_max)
                            break

                        try:
                            api_result = resp.json()
                        except Exception:
                            print(f"\n  ⚠️  Invalid JSON on page {page_num}.")
                            break

                        items = api_result.get("items", [])
                        if not items:
                            print(f"\r  ✅ No more reels (page {page_num}).              ")
                            break

                        for item in items:
                            media = item.get("media", item)
                            code = media.get("code") or media.get("shortcode")
                            if code and code not in reels:
                                reels[code] = {
                                    "shortcode": code,
                                    "url": f"https://www.instagram.com/reel/{code}/"
                                }

                        new_count = len(reels) - len(existing_reels)
                        print(f"\r  📌 {len(reels)} reels found (+{new_count} new) — page {page_num}   ", end="", flush=True)

                        paging = api_result.get("paging_info", {})
                        more_available = paging.get("more_available", False)

                        # After page 1, if more reels exist, ask user how many to collect
                        if page_num == 1 and more_available:
                            print()
                            print(f"\n  @{username} has many reels.")
                            raw = input(f"  How many do you want to index? [enter a number, or 'all']: ").strip().lower()
                            if raw == "all":
                                user_max = max_reels
                            else:
                                try:
                                    user_max = int(raw)
                                    if user_max <= 0:
                                        user_max = len(reels)
                                        more_available = False
                                except ValueError:
                                    print(f"  Invalid input — collecting {len(reels)} reels (page 1 only).")
                                    user_max = len(reels)
                                    more_available = False

                        # Check if we've reached the user-requested amount
                        if len(reels) >= user_max:
                            print(f"\n  ✅ Collected {len(reels)} reels as requested.")
                            break

                        if not more_available:
                            print(f"\n  ✅ All reels collected.")
                            break
                        max_id = paging.get("max_id")
                        if not max_id:
                            break

                        time.sleep(1.5)

                    print()
            else:
                print(f"  ⚠️  Could not resolve user ID — falling back to DOM scroll.")
                _collect_reels_scroll_fallback(page, reels, existing_reels, max_reels)

        except KeyboardInterrupt:
            print("\n  ⚠️  Interrupted. Saving what we have...")
        except Exception as e:
            print(f"\n  ⚠️  API error: {e} — falling back to DOM scroll.")
            _collect_reels_scroll_fallback(page, reels, existing_reels, max_reels)

        # Export cookies for yt-dlp
        export_cookies_netscape(context, cookies_path)
        context.close()

    with open(json_path, 'w') as f:
        json.dump(list(reels.values()), f, indent=4)

    print(f"  ✅ Done: {len(reels)} reels indexed.")
