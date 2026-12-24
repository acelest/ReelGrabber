import os
import json
import sys
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reelgrabber.downloader import download_reels, reel_date


def make_reels_json(path, count):
    reels = [
        {"shortcode": f"REEL{i:03d}", "url": f"https://www.instagram.com/reel/REEL{i:03d}/"}
        for i in range(count)
    ]
    path.write_text(json.dumps(reels))
    return reels


def test_free_auto_last_15(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("REELGRABBER_PRO", raising=False)
    monkeypatch.chdir(tmp_path)

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    make_reels_json(data_dir / "reels.json", 30)

    videos_dir = tmp_path / "videos" / "testuser"
    videos_dir.mkdir(parents=True)

    with patch("subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        download_reels("testuser", data_dir=str(data_dir), reels_dir=str(videos_dir))

    output = capsys.readouterr().out
    assert "auto-selecting last 15" in output


def test_free_limit_cap(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("REELGRABBER_PRO", raising=False)
    monkeypatch.chdir(tmp_path)

    # Create an isolated src structure so multi-creator check doesn't see real data/
    fake_src = tmp_path / "src" / "reelgrabber"
    fake_src.mkdir(parents=True)
    (fake_src / "__init__.py").write_text("")
    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    make_reels_json(data_dir / "reels.json", 30)

    videos_dir = tmp_path / "videos" / "testuser"
    videos_dir.mkdir(parents=True)

    # Patch __file__ in downloader module to point to our fake structure
    import reelgrabber.downloader as dl_mod
    monkeypatch.setattr(dl_mod.os.path, "abspath",
                        lambda p: str(fake_src / "downloader.py") if p == dl_mod.__file__ else os.path.abspath(p))

    with patch("subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        download_reels("testuser", data_dir=str(data_dir), reels_dir=str(videos_dir), last=20)

    output = capsys.readouterr().out
    # With --last 20 the reels list has 20 entries, which exceeds the 15 cap
    assert "15 reels max" in output


def test_pro_no_limit(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("REELGRABBER_PRO", "1")
    monkeypatch.chdir(tmp_path)

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    make_reels_json(data_dir / "reels.json", 30)

    videos_dir = tmp_path / "videos" / "testuser"
    videos_dir.mkdir(parents=True)

    with patch("subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        download_reels("testuser", data_dir=str(data_dir), reels_dir=str(videos_dir))

    output = capsys.readouterr().out
    assert "30 reels selected" in output
    assert "15 reels max" not in output


# --- Order, numbering, batches ---

NEW, MID, OLD = "DdjnEFyIc81", "DdWnpkfoAq-", "DNAAAAAAAAA"


def setup_reels(tmp_path, monkeypatch, codes=(OLD, NEW, MID)):
    monkeypatch.setenv("REELGRABBER_PRO", "1")
    monkeypatch.chdir(tmp_path)
    data_dir, videos_dir = tmp_path / "data" / "u", tmp_path / "videos" / "u"
    data_dir.mkdir(parents=True)
    videos_dir.mkdir(parents=True)
    (data_dir / "reels.json").write_text(json.dumps(
        [{"shortcode": c, "url": f"https://www.instagram.com/reel/{c}/"} for c in codes]))
    return str(data_dir), videos_dir


def fake_ytdlp(returncode=0):
    """Stand-in for yt-dlp: writes the .mp4 it was asked for."""
    def run(cmd, **kwargs):
        if returncode == 0:
            open(cmd[cmd.index("-o") + 1].replace("%(ext)s", "mp4"), "w").close()
        return MagicMock(returncode=returncode, stderr="")
    return run


def run_download(data_dir, videos_dir, returncode=0, **options):
    with patch("reelgrabber.downloader.check_ytdlp", return_value=True), \
         patch("reelgrabber.downloader._resolve_cookies", return_value=[]), \
         patch("reelgrabber.downloader._open_folder"), \
         patch("reelgrabber.downloader.time.sleep") as sleep, \
         patch("subprocess.run", side_effect=fake_ytdlp(returncode)) as run:
        download_reels("u", data_dir=data_dir, reels_dir=str(videos_dir), **options)
    return run.call_count, sleep.call_count


def test_date_from_shortcode():
    assert reel_date(NEW) == "2026-09-21"
    assert reel_date(MID) == "2026-09-16"


def test_newest_is_001(tmp_path, monkeypatch):
    data_dir, videos = setup_reels(tmp_path, monkeypatch)
    run_download(data_dir, videos)
    names = sorted(os.listdir(videos))
    assert names[0] == f"001_2026-09-21_u_{NEW}.mp4"
    assert names[1] == f"002_2026-09-16_u_{MID}.mp4"
    assert names[2].startswith("003_") and names[2].endswith(f"_u_{OLD}.mp4")


def test_batches_continue_where_they_stopped(tmp_path, monkeypatch):
    data_dir, videos = setup_reels(tmp_path, monkeypatch)
    assert run_download(data_dir, videos, batch=2, pause=5) == (2, 1)
    assert run_download(data_dir, videos, batch=2, pause=5) == (1, 0)
    assert run_download(data_dir, videos, batch=2, pause=5) == (0, 0)
    assert len(os.listdir(videos)) == 3


def test_old_names_and_new_reel_are_renumbered(tmp_path, monkeypatch):
    data_dir, videos = setup_reels(tmp_path, monkeypatch, codes=(NEW, MID))
    (videos / f"u_{MID}.mp4").write_text("old name")
    (videos / f"001_2026-09-21_u_{NEW}.mp4").write_text("kept")
    assert run_download(data_dir, videos)[0] == 0
    assert (videos / f"002_2026-09-16_u_{MID}.mp4").read_text() == "old name"
    newer = "DeAAAAAAAAA"
    (tmp_path / "data" / "u" / "reels.json").write_text(json.dumps(
        [{"shortcode": c, "url": "x"} for c in (NEW, MID, newer)]))
    assert run_download(data_dir, videos)[0] == 1
    assert (videos / f"002_2026-09-21_u_{NEW}.mp4").read_text() == "kept"
    assert (videos / f"003_2026-09-16_u_{MID}.mp4").read_text() == "old name"


def test_partial_file_is_not_counted_as_done(tmp_path, monkeypatch):
    data_dir, videos = setup_reels(tmp_path, monkeypatch, codes=(NEW,))
    (videos / f"001_2026-09-21_u_{NEW}.mp4.part").write_text("cut")
    assert run_download(data_dir, videos)[0] == 1


def test_stops_after_three_failures_in_a_row(tmp_path, monkeypatch):
    codes = [NEW, MID, OLD, "DMAAAAAAAAA", "DLAAAAAAAAA"]
    data_dir, videos = setup_reels(tmp_path, monkeypatch, codes=codes)
    assert run_download(data_dir, videos, returncode=1)[0] == 3
