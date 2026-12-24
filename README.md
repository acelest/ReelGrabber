<p align="center">
  <br/>
  <h1 align="center">
    <img src="assets/badge.png" alt="ReelGrabber" height="80" />
    <br/>ReelGrabber
  </h1>
  <p align="center">
    <strong>Your favorite creators. No scroll. Just audio.</strong>
  </p>
  <p align="center">
    <img src="https://img.shields.io/badge/python-3.10+-yellow?style=flat-square" />
    <img src="https://img.shields.io/badge/platform-macOS%20%7C%20Linux%20%7C%20Windows-lightgrey?style=flat-square" />
    <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" />
  </p>
  <p align="center">
    <a href="https://reelgrabber.gumroad.com/l/reelgrabber-pro">
      <img src="https://img.shields.io/badge/Get%20PRO-$5%20one--time-ff0050?style=for-the-badge&logo=gumroad&logoColor=white" />
    </a>
  </p>
  <p align="center">
    <strong>Less than a coffee. Unlimited reels, unlimited creators, forever.</strong><br/>
    <a href="https://reelgrabber.gumroad.com/l/reelgrabber-pro">→ reelgrabber.gumroad.com/l/reelgrabber-pro</a>
  </p>
</p>

---

<p align="center">
  <img src="assets/cover.png" height="120" style="border-radius:12px; margin:6px;" />
  &nbsp;&nbsp;
  <img src="assets/cover_aliabdaal.jpg" height="120" style="border-radius:12px; margin:6px;" />
  &nbsp;&nbsp;
  <img src="assets/cover_defuentes.jpg" height="120" style="border-radius:12px; margin:6px;" />
</p>

---

Turn Instagram Reels into perfectly tagged, fully offline podcast albums.
One command. No app. No algorithm. Just audio.

---

## Quick Start

```bash
git clone https://github.com/acelest/ReelGrabber
cd ReelGrabber
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
playwright install firefox
```

```bash
./reelgrabber aliabdaal --collect
./reelgrabber aliabdaal --download
./reelgrabber aliabdaal --build-podcast
# → data/aliabdaal/aliabdaal_medley.mp3
```

> ReelGrabber uses your existing Firefox session. No passwords, no API keys.
> First time: `./reelgrabber --login`

---

## Requirements

| Tool | macOS | Linux | Windows |
|------|-------|-------|---------|
| **yt-dlp** | `brew install yt-dlp` | `sudo apt install yt-dlp` | `winget install yt-dlp` |
| **ffmpeg** | `brew install ffmpeg` | `sudo apt install ffmpeg` | `choco install ffmpeg` |
| **Firefox** | [Download](https://download.mozilla.org/?product=firefox-latest-ssl&os=osx&lang=en-US) | [Download](https://download.mozilla.org/?product=firefox-latest-ssl&os=linux64&lang=en-US) | [Download](https://download.mozilla.org/?product=firefox-latest-ssl&os=win64&lang=en-US) |

---

## Usage

```bash
./reelgrabber <username> --collect            # index all reels
./reelgrabber <username> --download           # download .mp4 videos
./reelgrabber <username> --build-podcast      # merge into one crossfaded MP3
./reelgrabber <username> --build-podcast --split  # [PRO] individual MP3 per reel
./reelgrabber <username> --download --last 10 # last 10 reels only
./reelgrabber <username> --download --batch 30 --pause 8  # 30 new videos, 8 s apart; run again for the next 30
./reelgrabber <username> --export csv         # export metadata to CSV
./reelgrabber --all --collect                 # [PRO] process all creators.yaml

# Download a single specific reel (no --collect needed)
./reelgrabber <username> --reel <url>
./reelgrabber <username> --reel <url> --build-podcast --split
```

> `--reel` auto-fetches the creator's profile pic if missing, so cover art + badge are always embedded.

---

## FREE vs PRO

| | FREE | PRO |
|---|:---:|:---:|
| Reels per creator | 15 | Unlimited |
| Creators | 1 | Unlimited |
| Podcast medley | ✅ | ✅ |
| Split album (per-reel MP3s) | ❌ | ✅ |
| Smart updates (`--update`) | ❌ | ✅ |
| Custom metadata & cover | ❌ | ✅ |
| **Price** | Free | **$5 one-time** |

**Get PRO:** [reelgrabber.gumroad.com/l/reelgrabber-pro](https://reelgrabber.gumroad.com/l/reelgrabber-pro)

```bash
./reelgrabber --activate YOUR-LICENSE-KEY
./reelgrabber --status
```

---

## Output

```
data/<username>/
├── reels.json              # indexed shortcodes
├── metadata.json           # creator name & info
├── profile.jpg             # profile picture
├── <username>_medley.mp3   # final podcast
└── audio/
    ├── cover_final.jpg
    └── <username> - Reel 01.mp3   # [PRO] individual tracks

videos/<username>/          # downloaded .mp4 (safe to delete after build)
exports/                    # CSV exports
```

---

## Why

Instagram is great. The feed isn't.
The algorithm is designed for captivity. You open the app to learn and leave 45 minutes later having forgotten why you came.

ReelGrabber pulls your favorite creators out of the feed and puts them in your podcast app — offline, tagged, ready to listen while you walk, drive, or work.

---

## Support

- Bug? [Open an issue](https://github.com/acelest/ReelGrabber/issues)
- PRO: [reelgrabber.gumroad.com/l/reelgrabber-pro](https://reelgrabber.gumroad.com/l/reelgrabber-pro)
