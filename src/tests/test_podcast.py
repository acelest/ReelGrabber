import os
import json
import sys
from unittest.mock import patch, MagicMock
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reelgrabber.podcast import apply_branding, build_podcast


def make_jpeg(path, size=(200, 200)):
    img = Image.new("RGB", size, color=(100, 150, 200))
    img.save(path, "JPEG")


def test_apply_branding_creates_output(tmp_path):
    src = str(tmp_path / "profile.jpg")
    out = str(tmp_path / "branded.jpg")
    make_jpeg(src)
    result = apply_branding(src, out)
    assert result is True
    assert os.path.exists(out)


def test_apply_branding_with_custom_badge(tmp_path, monkeypatch):
    src = str(tmp_path / "profile.jpg")
    out = str(tmp_path / "branded.jpg")
    make_jpeg(src)

    assets_dir = tmp_path / "assets"
    assets_dir.mkdir()
    badge_path = assets_dir / "badge.png"
    badge_img = Image.new("RGBA", (50, 20), color=(255, 0, 0, 200))
    badge_img.save(str(badge_path), "PNG")

    monkeypatch.chdir(tmp_path)
    result = apply_branding(src, out)
    assert result is True
    assert os.path.exists(out)


def test_apply_branding_missing_source(tmp_path):
    result = apply_branding(str(tmp_path / "missing.jpg"), str(tmp_path / "out.jpg"))
    assert result is False


def test_build_podcast_free_tags_and_merges(tmp_path, monkeypatch):
    """FREE user gets MP3s tagged with auto metadata + medley merge."""
    monkeypatch.delenv("REELGRABBER_PRO", raising=False)
    monkeypatch.chdir(tmp_path)

    videos_dir = tmp_path / "videos"
    videos_dir.mkdir()
    audio_dir = tmp_path / "audio"
    audio_dir.mkdir()

    # Create data dir with metadata (simulates post-collect state)
    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    with open(data_dir / "metadata.json", "w") as f:
        json.dump({"username": "testuser", "full_name": "Test User"}, f)
    make_jpeg(str(data_dir / "profile.jpg"))

    fake_mp4 = videos_dir / "testreel.mp4"
    fake_mp4.write_bytes(b"fake")
    (audio_dir / "testreel.mp3").write_bytes(b"fakeaudio")

    with patch("subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        build_podcast("testuser", videos_dir=str(videos_dir), audio_dir=str(audio_dir))

    # subprocess.run should have been called for:
    # 1. tagging individual MP3 (with cover + metadata)
    # 2. ffmpeg concat (medley)
    # 3. tagging medley
    assert mock_run.call_count >= 2
    # Check that artist metadata was passed
    all_args = str(mock_run.call_args_list)
    assert "Test User" in all_args


def test_build_podcast_free_ignores_custom_metadata(tmp_path, monkeypatch):
    """FREE user cannot use custom metadata — falls back to auto."""
    monkeypatch.delenv("REELGRABBER_PRO", raising=False)
    monkeypatch.chdir(tmp_path)

    videos_dir = tmp_path / "videos"
    videos_dir.mkdir()
    audio_dir = tmp_path / "audio"
    audio_dir.mkdir()

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    with open(data_dir / "metadata.json", "w") as f:
        json.dump({"username": "testuser", "full_name": "Test User"}, f)

    fake_mp4 = videos_dir / "testreel.mp4"
    fake_mp4.write_bytes(b"fake")
    (audio_dir / "testreel.mp3").write_bytes(b"fakeaudio")

    with patch("subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        build_podcast("testuser", videos_dir=str(videos_dir), audio_dir=str(audio_dir),
                       split=True, custom_title="Custom", custom_artist="Custom Artist")

    # Custom metadata should NOT appear (FREE ignores it)
    all_args = str(mock_run.call_args_list)
    assert "Custom Artist" not in all_args
    assert "Test User" in all_args


def test_build_podcast_free_split_forced_to_medley(tmp_path, monkeypatch, capsys):
    """FREE user passing --split gets redirected to medley, not split."""
    monkeypatch.delenv("REELGRABBER_PRO", raising=False)
    monkeypatch.chdir(tmp_path)

    videos_dir = tmp_path / "videos"
    videos_dir.mkdir()
    audio_dir = tmp_path / "audio"
    audio_dir.mkdir()

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    with open(data_dir / "metadata.json", "w") as f:
        json.dump({"username": "testuser", "full_name": "Test User"}, f)

    (videos_dir / "testreel.mp4").write_bytes(b"fake")
    (audio_dir / "testreel.mp3").write_bytes(b"fakeaudio")

    with patch("subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        build_podcast("testuser", videos_dir=str(videos_dir), audio_dir=str(audio_dir), split=True)

    output = capsys.readouterr().out
    assert "FREE plan: split mode is PRO-only" in output
    # Medley concat should have been called (not split-only)
    all_args = str(mock_run.call_args_list)
    assert "concat" in all_args or mock_run.call_count >= 2


def test_build_podcast_split_mode_no_medley(tmp_path, monkeypatch):
    monkeypatch.setenv("REELGRABBER_PRO", "1")
    monkeypatch.chdir(tmp_path)

    videos_dir = tmp_path / "videos"
    videos_dir.mkdir()
    audio_dir = tmp_path / "audio"
    audio_dir.mkdir()

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    with open(data_dir / "metadata.json", "w") as f:
        json.dump({"username": "testuser", "full_name": "Test User"}, f)

    fake_mp4 = videos_dir / "testreel.mp4"
    fake_mp4.write_bytes(b"fake")
    fake_mp3 = audio_dir / "testreel.mp3"
    fake_mp3.write_bytes(b"fakeaudio")

    with patch("subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        build_podcast("testuser", videos_dir=str(videos_dir), audio_dir=str(audio_dir), split=True)

    # In split mode, no medley file is assembled (no concat call)
    medley = tmp_path / "testuser_medley.mp3"
    assert not medley.exists()


def test_custom_metadata_pro(tmp_path, monkeypatch):
    """PRO user gets custom metadata applied."""
    monkeypatch.setenv("REELGRABBER_PRO", "1")
    monkeypatch.chdir(tmp_path)

    videos_dir = tmp_path / "videos"
    videos_dir.mkdir()
    audio_dir = tmp_path / "audio"
    audio_dir.mkdir()

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    with open(data_dir / "metadata.json", "w") as f:
        json.dump({"username": "testuser", "full_name": "Test User"}, f)

    fake_mp4 = videos_dir / "testreel.mp4"
    fake_mp4.write_bytes(b"fake")
    (audio_dir / "testreel.mp3").write_bytes(b"fakeaudio")

    with patch("subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        build_podcast("testuser", videos_dir=str(videos_dir), audio_dir=str(audio_dir),
                       split=True, custom_title="My Show", custom_artist="DJ Me", custom_album="Best Of")

    all_args = str(mock_run.call_args_list)
    assert "DJ Me" in all_args
    assert "Best Of" in all_args
