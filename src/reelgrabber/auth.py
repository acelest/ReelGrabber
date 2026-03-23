import os
import platform
import time

SUPPORTED_BROWSERS = ("firefox", "chrome")
COOKIES_PATH = os.path.join("config", "instagram_cookies.txt")
_OS = platform.system()


def _get_profile_dir(root_dir, browser):
    return os.path.join(root_dir, "config", f"{browser}_profile")


def _get_playwright_browser(p, browser, user_data_dir, headless):
    """Launch the right Playwright persistent context for the given browser."""
    kwargs = dict(
        user_data_dir=user_data_dir,
        headless=headless,
        viewport={"width": 414, "height": 896},
        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)",
    )
    if browser == "chrome":
        return p.chromium.launch_persistent_context(**kwargs, channel="chrome")
    return p.firefox.launch_persistent_context(**kwargs)


def _install_hint(browser):
    from reelgrabber.deps import _install_hint_browser
    return _install_hint_browser(browser)


def _load_firefox_cookies_direct():
    """Fallback: read Instagram cookies directly from Firefox SQLite.
    Handles standard, Snap, and Flatpak Firefox installations."""
    import glob
    import sqlite3
    import shutil
    import tempfile
    import http.cookiejar

    home = os.path.expanduser("~")
    search_paths = [
        os.path.join(home, ".mozilla/firefox/*/cookies.sqlite"),
        os.path.join(home, "snap/firefox/common/.mozilla/firefox/*/cookies.sqlite"),
        os.path.join(home, ".var/app/org.mozilla.firefox/.mozilla/firefox/*/cookies.sqlite"),
    ]

    for pattern in search_paths:
        for db_path in glob.glob(pattern):
            tmp = tempfile.mktemp(suffix=".sqlite")
            try:
                shutil.copy2(db_path, tmp)
                wal = db_path + "-wal"
                if os.path.exists(wal):
                    shutil.copy2(wal, tmp + "-wal")

                conn = sqlite3.connect(tmp)
                rows = conn.execute(
                    "SELECT name, value, host, path, isSecure, expiry, isHttpOnly "
                    "FROM moz_cookies WHERE host LIKE '%instagram.com'"
                ).fetchall()
                conn.close()

                if not rows:
                    continue

                # Check if sessionid is present
                has_session = any(r[0] == "sessionid" for r in rows)
                if not has_session:
                    continue

                # Build a cookie jar compatible with the existing code
                jar = []
                for name, value, host, path, secure, expiry, httponly in rows:
                    cookie = http.cookiejar.Cookie(
                        version=0, name=name, value=value,
                        port=None, port_specified=False,
                        domain=host, domain_specified=True, domain_initial_dot=host.startswith('.'),
                        path=path, path_specified=True,
                        secure=bool(secure), expires=expiry,
                        discard=False, comment=None, comment_url=None,
                        rest={"HttpOnly": ""} if httponly else {},
                    )
                    jar.append(cookie)
                print(f"  🍪 Found {len(jar)} Instagram cookies from system Firefox.")
                return jar
            except Exception:
                continue
            finally:
                if os.path.exists(tmp):
                    os.remove(tmp)
                if os.path.exists(tmp + "-wal"):
                    os.remove(tmp + "-wal")

    return None


def load_system_cookies(browser="firefox"):
    """Load Instagram cookies from the user's real system browser.
    Returns a list of cookie dicts in Playwright format, or None on failure.
    Handles OS-specific browser profile locations."""
    try:
        import browser_cookie3
    except ImportError:
        print("  Warning: browser-cookie3 not installed. Run: pip install browser-cookie3")
        return None

    # Try browser-cookie3 first, then direct SQLite fallback for Snap/Flatpak Firefox
    cj = None
    try:
        if browser == "chrome":
            cj = browser_cookie3.chrome(domain_name=".instagram.com")
        else:
            cj = browser_cookie3.firefox(domain_name=".instagram.com")
    except PermissionError:
        if browser == "firefox":
            print(f"  Error: cannot read Firefox cookies — is Firefox still running?")
            if _OS == "Linux":
                print("  Close Firefox or try: cp ~/.mozilla/firefox/*.default-release/cookies.sqlite /tmp/")
            elif _OS == "Darwin":
                print("  Close Firefox completely (Cmd+Q), then retry.")
            else:
                print("  Close Firefox completely, then retry.")
        else:
            print(f"  Error: cannot read Chrome cookies — permission denied.")
            if _OS == "Linux":
                print("  This can happen if Chrome is using a locked keyring.")
            elif _OS == "Darwin":
                print("  macOS may prompt for Keychain access — allow it.")
        return None
    except Exception as e:
        print(f"  Warning: could not read {browser} cookies via browser-cookie3: {e}")
        cj = None

    # Fallback: read directly from Firefox SQLite (handles Snap, Flatpak, standard)
    if not cj and browser == "firefox":
        cj = _load_firefox_cookies_direct()

    if not cj:
        print(f"  Make sure {browser.capitalize()} is installed and you've logged in to Instagram.")
        return None

    cookies = []
    for c in cj:
        cookies.append({
            "name": c.name,
            "value": c.value,
            "domain": c.domain,
            "path": c.path,
            "secure": c.secure,
            "httpOnly": bool(c.has_nonstandard_attr("HttpOnly") if hasattr(c, 'has_nonstandard_attr') else False),
            "expires": int(c.expires) if c.expires else -1,
        })

    if not cookies:
        return None

    return cookies


def inject_cookies_into_context(context, cookies):
    """Inject system browser cookies into a Playwright context."""
    if not cookies:
        return
    pw_cookies = []
    for c in cookies:
        cookie = {
            "name": c["name"],
            "value": c["value"],
            "domain": c["domain"],
            "path": c["path"],
        }
        if c.get("secure"):
            cookie["secure"] = True
        if c.get("expires") and c["expires"] > 0:
            cookie["expires"] = c["expires"]
        pw_cookies.append(cookie)
    context.add_cookies(pw_cookies)


def export_cookies_netscape(context, path):
    """Export Playwright session cookies to Netscape HTTP Cookie File format for yt-dlp."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cookies = context.cookies()
    with open(path, "w") as f:
        f.write("# Netscape HTTP Cookie File\n")
        for c in cookies:
            domain = c.get("domain", "")
            flag = "TRUE" if domain.startswith(".") else "FALSE"
            secure = "TRUE" if c.get("secure") else "FALSE"
            expires = int(c.get("expires", 0)) if c.get("expires", -1) != -1 else 0
            name = c.get("name", "")
            value = c.get("value", "")
            path_val = c.get("path", "/")
            f.write(f"{domain}\t{flag}\t{path_val}\t{secure}\t{expires}\t{name}\t{value}\n")


def export_system_cookies_netscape(browser, path):
    """Export system browser Instagram cookies directly to Netscape format for yt-dlp."""
    cookies = load_system_cookies(browser)
    if not cookies:
        return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("# Netscape HTTP Cookie File\n")
        for c in cookies:
            domain = c.get("domain", "")
            flag = "TRUE" if domain.startswith(".") else "FALSE"
            secure = "TRUE" if c.get("secure") else "FALSE"
            expires = int(c.get("expires", 0)) if c.get("expires", -1) != -1 else 0
            f.write(f"{domain}\t{flag}\t{c['path']}\t{secure}\t{expires}\t{c['name']}\t{c['value']}\n")
    return True


def is_logged_in(page):
    """Return True if the current page shows authenticated Instagram content.
    Detects login pages, challenge pages, consent screens, and age gates."""
    url = page.url
    blocked_paths = ["/accounts/login/", "/challenge/", "/accounts/consent/",
                     "/accounts/age_verification/", "/privacy/consent/"]
    if any(p in url for p in blocked_paths):
        return False
    # Also check for cookie consent dialog overlay that can block interaction
    try:
        consent_button = page.query_selector('button[data-cookiebanner="accept_button"]')
        if consent_button:
            consent_button.click()
    except Exception:
        pass
    return True


def login_instagram(browser="firefox", root_dir=None):
    """
    Open browser in visible mode so the user can log in to Instagram.
    Fallback for when system cookie import fails (2FA challenge, etc).
    """
    from playwright.sync_api import sync_playwright

    if root_dir is None:
        root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

    user_data_dir = _get_profile_dir(root_dir, browser)
    os.makedirs(user_data_dir, exist_ok=True)
    cookies_path = os.path.join(root_dir, COOKIES_PATH)

    print(f"\n  Opening {browser.capitalize()} for Instagram login...")
    print("  Log in to Instagram, then come back here.")
    print("  ReelGrabber detects when you're done.\n")

    with sync_playwright() as p:
        try:
            context = _get_playwright_browser(p, browser, user_data_dir, headless=False)
        except Exception as e:
            print(f"  Error launching {browser}: {e}")
            print(f"  {_install_hint(browser)}")
            return False

        page = context.pages[0]
        page.goto("https://www.instagram.com/accounts/login/", wait_until="domcontentloaded", timeout=60000)

        timeout = 180
        start = time.time()
        logged_in = False
        while time.time() - start < timeout:
            if is_logged_in(page) and "instagram.com" in page.url:
                logged_in = True
                break
            time.sleep(2)

        if not logged_in:
            print("  Login timed out. Try again.")
            context.close()
            return False

        print("  Login successful! Saving session...")
        export_cookies_netscape(context, cookies_path)
        context.close()

    print(f"  Session saved. You can now run --collect.")
    return True
