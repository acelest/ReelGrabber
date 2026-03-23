import os
import json
import sys
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reelgrabber.downloader import download_reels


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
