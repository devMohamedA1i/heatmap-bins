import json

from geo_heatmap_bins import hex_bins, normalize_density, square_bins
from geo_heatmap_bins.cli import main

POINTS = [(0.1, 0.1), (0.2, 0.2), (0.9, 0.9), (5.0, 5.0)]


def test_square_bins():
    bins = square_bins(POINTS, cell_size=1.0)
    dense = [b for b in bins if b["count"] == 3][0]
    assert dense["center"] == [0.5, 0.5]
    normalized = normalize_density(bins)
    assert max(b["intensity"] for b in normalized) == 1.0


def test_hex_bins_assign_nearest():
    bins = hex_bins(POINTS, radius=1.0)
    assert sum(b["count"] for b in bins) == 4
    assert all(b["count"] > 0 for b in bins)


def test_cli(capsys):
    assert main(["--mode", "hex", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload
