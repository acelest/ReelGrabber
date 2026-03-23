# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

ReelGrabber is a CLI tool that downloads Instagram Reels, converts them to MP3, and assembles them into a branded podcast file. It has Free/PRO tiers gated by the `REELGRABBER_PRO=1` environment variable.

## Setup & Running

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
playwright install firefox
```

Run the CLI (must be executed from the repo root):
```bash
./reelgrabber <username> --collect
./reelgrabber <username> --download
./reelgrabber <username> --build-podcast [--split] [--cover path/to/cover.jpg]
./reelgrabber <username> --export csv
./reelgrabber --all --collect   # uses creators.yaml
REELGRABBER_PRO=1 ./reelgrabber <username> --update
```

External dependencies: `yt-dlp` (must be on PATH), `ffmpeg`, `playwright` with Firefox.

## Architecture

```
reelgrabber          # CLI entry point (Click), adds src/ to sys.path
src/reelgrabber/
  grabber.py         # collect_reels(): Playwright scraper — scrolls Instagram /reels/ page,
                     #   extracts shortcodes, saves to data/<username>/reels.json,
                     #   downloads profile pic and metadata.json
  downloader.py      # download_reels(): reads reels.json, calls yt-dlp with Firefox cookies,
                     #   saves .mp4 to videos/<username>/
  podcast.py         # build_podcast(): ffmpeg pipeline — MP4->MP3 conversion, concat medley,
                     #   ID3 tagging with cover art; apply_branding() overlays badge on cover
  exporter.py        # export_to_csv(): dumps reels.json to exports/<username>_reels.csv
src/reelgrabber/scraper.py        # Legacy standalone script (hardcoded to leoballar, not used by CLI)
src/reelgrabber/download_reels.py # Legacy standalone script (not used by CLI)
```

### Data layout

```
data/<username>/
  reels.json         # Indexed reel shortcodes + URLs (source of truth)
  metadata.json      # {username, full_name}
  profile.jpg        # Creator profile picture
  audio/             # Intermediate MP3s + cover_final.jpg
  <username>_medley.mp3  # Final podcast output
videos/<username>/   # Downloaded .mp4 files
exports/             # CSV exports
config/firefox_profile/  # Persistent Firefox profile (Playwright auth session)
assets/badge.png     # Optional: custom branding badge overlaid on podcast cover
```

### Free vs PRO gates

PRO is activated by `REELGRABBER_PRO=1`. Limits enforced in each module independently:
- `grabber.py`: 1 creator limit (FREE)
- `downloader.py`: 1 creator + 15 reels limit (FREE); `--update` flag blocked (FREE)
- `podcast.py`: FREE gets full pipeline (MP3 + tags + cover + medley) with auto metadata.
  PRO adds custom metadata (--title/--artist/--album) and custom cover (--cover).

### Multi-creator support

Pass `--all` to iterate over `creators.yaml` (format: `creators: {username: {enabled: true}}`).
