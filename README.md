# ReelGrabber

> **"Your favorite creators. No feed. No algo. Just audio."**

Listen to your favorite Instagram creators like a podcast, without the noise of the algorithm. No infinite scroll, no notifications, no distractions. Just the content from the people you actually chose.

Download reels from any creator, get the videos or convert them to MP3 — split per reel (album mode) or merged into one podcast file (medley). Clean metadata and cover art included, even on the free tier.

## Setup

```bash
git clone https://github.com/acelest/ReelGrabber
cd ReelGrabber
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
playwright install firefox   # or: playwright install chromium
```

> **Note:** The `./reelgrabber` script auto-detects the local `venv/` and uses it automatically. No need to activate it manually each time.

### Requirements

| Dependency | macOS | Linux | Windows |
|------------|-------|-------|---------|
| **yt-dlp** | `brew install yt-dlp` | `pip install yt-dlp` | `pip install yt-dlp` |
| **ffmpeg** | `brew install ffmpeg` | `sudo apt install ffmpeg` | `choco install ffmpeg` |
| **Browser** | Firefox or Chrome | Firefox or Chrome | Firefox or Chrome |

ReelGrabber checks for missing dependencies at startup and tells you exactly what to install.

## Prerequisite: be logged in to Instagram

ReelGrabber uses your existing browser session. Just make sure you're logged in to Instagram in Firefox or Chrome — that's it.

When you run `--collect`, ReelGrabber automatically imports your cookies. No extra setup.

If auto-import fails (rare — e.g., locked Firefox profile, Chrome keyring issue, 2FA challenge), use the manual fallback:

```bash
./reelgrabber --login                      # Firefox (default)
./reelgrabber --login --browser chrome     # Chrome
```

### Auth details

- Cookies are auto-refreshed when older than 24h
- Cookie consent banners are auto-dismissed
- Auth errors during download are detected with a clear re-login message
- Works on macOS, Linux, and Windows with OS-specific error handling

## Usage

```bash
# 1. Index reels from any creator
./reelgrabber <username> --collect

# 2a. Download videos only
./reelgrabber <username> --download

# 2b. Album mode: individual tagged MP3s with cover art
./reelgrabber <username> --build-podcast --split

# 2c. Medley: one merged podcast file
./reelgrabber <username> --build-podcast

# Limit to last N or first N reels
./reelgrabber <username> --download --last 10
./reelgrabber <username> --download --first 5

# Export reel list to CSV
./reelgrabber <username> --export csv

# Multiple creators (creators.yaml)
./reelgrabber --all --collect
```

## What you get (even on FREE)

Every MP3 is properly tagged with:
- **Artist** = creator's display name (from Instagram profile)
- **Album** = "Creator Name Reels"
- **Title** = "Reel 01", "Reel 02", etc. — clean Apple Music-style track names
- **Track number** = `1/5`, `2/5`, etc.
- **Genre** = Podcast
- **Cover art** = creator's profile picture (500×500 min) with ReelGrabber badge (top-right pill, Apple Music style)
- **Crossfade** = 2s smooth fade between tracks in the medley (triangular curve)
- **Album artist** = creator name (prevents cover bleed between artists in Lollypop/iTunes)

Works out of the box with Apple Music, Lollypop, VLC, any podcast app.

After download and after podcast build, the output folder opens automatically so you can review or delete files before the next step.

## Free vs PRO

| Feature | FREE | PRO (€5 one-time) |
|---------|------|-------------------|
| Creators | 1 | Unlimited |
| Reels | Last 15 (auto) | Unlimited |
| Video download | Yes | Yes |
| Individual MP3s kept after build | No | **Yes** |
| Album mode (split, tagged MP3s) | No | **Yes** |
| Podcast medley (merged) | Yes | Yes |
| Auto cover (profile + badge) | Yes | Yes |
| Auto metadata (artist, album) | Yes | Yes |
| Custom cover image (`--cover`) | No | **Yes** |
| Custom metadata (`--title`, `--artist`, `--album`) | No | **Yes** |
| Incremental update (`--update`) | No | **Yes** |
| Unlimited creators (`--all`) | No | **Yes** |

**Activate PRO:** `export REELGRABBER_PRO=1`

## PRO: Custom metadata & cover

```bash
# Use your own cover image (badge is always applied)
REELGRABBER_PRO=1 ./reelgrabber <username> --build-podcast --cover path/to/cover.jpg

# Override ID3 tags
REELGRABBER_PRO=1 ./reelgrabber <username> --build-podcast \
  --title "My Podcast" --artist "Me" --album "Best Of 2024"
```

Place `assets/badge.png` to use a custom badge overlay on all covers.

## Output structure

```
data/<username>/
  reels.json           # indexed shortcodes
  metadata.json        # {username, full_name}
  profile.jpg          # creator profile pic
  audio/               # tagged MP3s + cover_final.jpg
  <username>_medley.mp3
videos/<username>/     # downloaded .mp4 files
exports/               # CSV exports
```

---

> Upgrade to PRO: https://gumroad.com/reelgrabber
