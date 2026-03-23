"""Dependency checks with OS-aware install hints."""
import platform
import shutil

_OS = platform.system()  # "Linux", "Darwin", "Windows"


def _install_hint_ffmpeg():
    if _OS == "Darwin":
        return "  Install it: brew install ffmpeg"
    if _OS == "Windows":
        return "  Install it: choco install ffmpeg  (or download from https://ffmpeg.org)"
    return "  Install it: sudo apt install ffmpeg  (or sudo dnf install ffmpeg)"


def _install_hint_ytdlp():
    if _OS == "Darwin":
        return "  Install it: brew install yt-dlp  (or pip install yt-dlp)"
    if _OS == "Windows":
        return "  Install it: pip install yt-dlp  (or winget install yt-dlp)"
    return "  Install it: pip install yt-dlp  (or sudo apt install yt-dlp)"


def _install_hint_browser(browser):
    if browser == "chrome":
        hint = "Make sure Google Chrome is installed, then run: playwright install chromium"
    else:
        if _OS == "Darwin":
            hint = "Make sure Firefox is closed, then run: playwright install firefox"
        elif _OS == "Windows":
            hint = "Close Firefox completely, then run: playwright install firefox"
        else:
            hint = "Make sure Firefox is closed (check: pgrep firefox), then run: playwright install firefox"
    return hint


def check_ffmpeg():
    """Return True if ffmpeg is on PATH, else print helpful error."""
    if shutil.which("ffmpeg"):
        return True
    print("  Error: ffmpeg is not installed or not on PATH.")
    print(_install_hint_ffmpeg())
    return False


def check_ytdlp():
    """Return True if yt-dlp is on PATH, else print helpful error."""
    if shutil.which("yt-dlp"):
        return True
    print("  Error: yt-dlp is not installed or not on PATH.")
    print(_install_hint_ytdlp())
    return False
