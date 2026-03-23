import os
import json
import sys
import csv

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reelgrabber.exporter import export_to_csv


def make_reels_json(path, count):
    reels = [
        {"shortcode": f"REEL{i:03d}", "url": f"https://www.instagram.com/reel/REEL{i:03d}/"}
        for i in range(count)
    ]
    path.write_text(json.dumps(reels))
    return reels


def count_csv_rows(csv_path):
    """Count rows in CSV (excluding header)."""
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return sum(1 for _ in reader)


def test_export_csv_basic(tmp_path, monkeypatch, capsys):
    """Export reels.json to CSV without filters."""
    monkeypatch.chdir(tmp_path)

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    make_reels_json(data_dir / "reels.json", 5)

    export_to_csv("testuser", data_dir=str(data_dir))

    csv_file = tmp_path / "exports" / "testuser_reels.csv"
    assert csv_file.exists()
    assert count_csv_rows(csv_file) == 5


def test_export_csv_with_last_filter(tmp_path, monkeypatch, capsys):
    """Export only last N reels with --last filter."""
    monkeypatch.chdir(tmp_path)

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    make_reels_json(data_dir / "reels.json", 10)

    export_to_csv("testuser", data_dir=str(data_dir), last=3)

    csv_file = tmp_path / "exports" / "testuser_reels.csv"
    assert csv_file.exists()
    assert count_csv_rows(csv_file) == 3

    # Verify last 3 reels are exported (REEL007, REEL008, REEL009)
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        shortcodes = [row["shortcode"] for row in reader]
        assert shortcodes == ["REEL007", "REEL008", "REEL009"]

    output = capsys.readouterr().out
    assert "last 3" in output


def test_export_csv_with_first_filter(tmp_path, monkeypatch, capsys):
    """Export only first N reels with --first filter."""
    monkeypatch.chdir(tmp_path)

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    make_reels_json(data_dir / "reels.json", 10)

    export_to_csv("testuser", data_dir=str(data_dir), first=3)

    csv_file = tmp_path / "exports" / "testuser_reels.csv"
    assert csv_file.exists()
    assert count_csv_rows(csv_file) == 3

    # Verify first 3 reels are exported (REEL000, REEL001, REEL002)
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        shortcodes = [row["shortcode"] for row in reader]
        assert shortcodes == ["REEL000", "REEL001", "REEL002"]

    output = capsys.readouterr().out
    assert "first 3" in output


def test_export_csv_missing_reels_json(tmp_path, monkeypatch, capsys):
    """Error when reels.json not found."""
    monkeypatch.chdir(tmp_path)

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)

    export_to_csv("testuser", data_dir=str(data_dir))

    output = capsys.readouterr().out
    assert "not found" in output


def test_export_csv_count_in_output(tmp_path, monkeypatch, capsys):
    """Output shows count of exported reels."""
    monkeypatch.chdir(tmp_path)

    data_dir = tmp_path / "data" / "testuser"
    data_dir.mkdir(parents=True)
    make_reels_json(data_dir / "reels.json", 7)

    export_to_csv("testuser", data_dir=str(data_dir), last=5)

    output = capsys.readouterr().out
    assert "5 reels" in output
