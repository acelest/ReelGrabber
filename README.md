<p align="center">
  <br/>
  <h1 align="center">
    <img src="assets/badge.png" alt="ReelGrabber Logo" height="80" />
    <br/>ReelGrabber
  </h1>
  <p align="center">
    <strong>Your favorite creators. No scroll. Just audio.</strong>
  </p>
  <p align="center">
    <img src="https://img.shields.io/badge/version-1.0.0-blue?style=flat-square" alt="Version" />
    <img src="https://img.shields.io/badge/python-3.10+-yellow?style=flat-square" alt="Python Version" />
    <img src="https://img.shields.io/badge/platform-macOS%20%7C%20Linux%20%7C%20Windows-lightgrey?style=flat-square" alt="Platform" />
    <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License" />
    <a href="https://vercel.com/blog/introducing-geist-pixel"><img src="https://img.shields.io/badge/Typography-Geist_Pixel-black?style=flat-square&logo=vercel&logoColor=white" alt="Powered by Vercel Geist Pixel" /></a>
  </p>
  <p align="center">
    <a href="https://gumroad.com/reelgrabber">
      <img src="https://img.shields.io/badge/Get%20PRO%20Version-$5-ff0050?style=for-the-badge&logo=gumroad&logoColor=white" alt="Get PRO" />
    </a>
  </p>
</p>

<br/>

<p align="center">
  <img src="assets/demo.gif" alt="ReelGrabber CLI Demo: ./reelgrabber de.la.fuentes --build-podcast" width="800" />
  <br/>
  <em>One command. Full podcast library.</em>
</p>

---

## ✨ Features

- 🎙️ **Download any creator's reels** without touching the Instagram app.
- 🎵 **Convert to MP3** (split per reel or merged into one seamless podcast).
- 🖼️ **Auto cover art** (uses creator's profile picture + premium branding badge).
- 🏷️ **Full ID3 metadata** (artist, album, track numbers automatically tagged).
- 🔒 **Local only** — no cloud, no tracking, uses your existing browser session.
- 🎧 **High-Fidelity Audio**: Direct stream extraction preserves 100% of the original Instagram AAC audio quality. Pure, lossless ingestion for your ears.
- 📱 **Native Ecosystem Ready**: Strict ID3v2 compliance for seamless drag & drop into iPhone, Android, or anywhere else.
- ⚡ **Works flawlessly with:**
  <br/>
  <img src="https://img.shields.io/badge/Apple_Music-999999?style=for-the-badge&logo=apple-music&logoColor=white" alt="Apple Music" />
  <img src="https://img.shields.io/badge/Spotify-1ED760?style=for-the-badge&logo=spotify&logoColor=white" alt="Spotify" />
  <img src="https://img.shields.io/badge/VLC-FF8800?style=for-the-badge&logo=vlc&logoColor=white" alt="VLC" />
  <img src="https://img.shields.io/badge/Windows_Media-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows Media Player" />

---

## 🚀 Quick Start

Extract your first podcast in under a minute.

```bash
git clone https://github.com/acelest/ReelGrabber
cd ReelGrabber
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
playwright install firefox

# Run the magic
./reelgrabber @username --collect
./reelgrabber @username --build-podcast
```
*(ReelGrabber automatically uses your active locally-logged-in Firefox Instagram session. No passwords to type.)*

---

## 📦 Requirements

| Dependency | macOS | Linux | Windows |
|------------|-------|-------|---------|
| **yt-dlp** | `brew install yt-dlp` | `sudo apt install yt-dlp` | `winget install yt-dlp` |
| **ffmpeg** | `brew install ffmpeg` | `sudo apt install ffmpeg` | `choco install ffmpeg` |
| **Browser** | Firefox | Firefox | Firefox |

*If you are not logged into Instagram on Firefox, simply run `./reelgrabber --login` to authenticate securely.*

---

## 💻 Usage

```bash
# 1. Index reels from any creator
./reelgrabber username --collect

# 2. Extract videos only (allows you to filter/delete before audio conversion)
./reelgrabber username --download

# 3a. Build Podcast: One seamless crossfaded audio file (Medley)
./reelgrabber username --build-podcast

# 3b. Build Album: Individual tagged MP3s (PRO)
./reelgrabber username --build-podcast --split

# 4. Filter by count (first or last N reels)
./reelgrabber username --download --last 10

# 5. Export metadata to CSV (Perfect for marketers & competitive research)
./reelgrabber username --export csv
```

---

## 💎 FREE vs PRO

| Feature | FREE | PRO ($5 one-time) |
|---------|:---:|:---:|
| Reels fetching limit | Last 15 | **Unlimited** |
| Creators limit | 1 | **Unlimited** (`--all`) |
| Podcast Medley (Merged audio) | ✅ | ✅ |
| Split Album Mode (Individual MP3s) | ❌ | **✅** |
| Smart Updates (`--update`) | ❌ | **✅** |
| Custom Metadata (`--title`, `--artist`) | ❌ | **✅** |
| Custom Cover Art (`--cover`) | ❌ | **✅** |

> **Activate PRO:** Set the environment variable `export REELGRABBER_PRO=1`

---

## 📂 Output Structure

```text
data/username/
├── reels.json           # Indexed reel shortcodes
├── metadata.json        # Creator full name & info
├── profile.jpg          # Fetched profile picture
├── username_medley.mp3  # Final merged podcast
└── audio/               
    ├── cover_final.jpg              # Branded cover art
    └── username - Reel 01.mp3       # (PRO) Tagged single tracks
videos/username/         # Downloaded MP4s (safe to delete after build)
exports/                 # Generated CSVs for marketers
```

---

## 🧘 Philosophy

**Instagram is great. The feed isn't.**  
The algorithms, the endless scrolling, the notifications – the entire platform is designed for captivity, not depth. You arrive to learn from a creator, and you leave 45 minutes later having forgotten why you opened the app. 

**ReelGrabber puts you back in control.**  
We built this to be the "*Pocket / Instapaper for Audio*". You choose the creators you actually value. You pull their content. And you listen to it on your own terms, in the background, without the noise of the web. Just audio.

---

## 🤝 Community & Support

- 🐛 Found a bug? [Open an issue](https://github.com/acelest/ReelGrabber/issues)
- 💬 Chat & feature requests: [Discord Community](#)
- 💎 Purchase PRO: [Get it on Gumroad](https://gumroad.com/reelgrabber)
- 🐦 Follow updates: [@acelestdev](#)
