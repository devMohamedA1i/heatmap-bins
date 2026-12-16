# geo-heatmap-bins

Hexagonal and square spatial binning aggregator for density heatmaps with normalized intensities. Built with Python for geospatial geometry, spatial indexing, and routing, it is designed to run locally and be exercised entirely offline in tests.

## Problem

Heatmaps need comparable bins: squares align to grids, hexagons remove directional bias. This aggregator bins weighted points both ways.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Square bins demo:

```bash
geo-heatmap-bins --mode square --cell-size 1 --json
```

3. Hex bins:

```bash
geo-heatmap-bins points.jsonl --mode hex --radius 2
```

## Architecture

Square bins floor-divide coordinates into a regular lattice. Hex bins enumerate pointy-top hex centers over the bbox (staggered rows) and assign each point to its nearest center; intensities normalize to the peak bin.

## Usage

```python
from geo_heatmap_bins import square_bins, normalize_density

bins = normalize_density(square_bins(points, 1.0))
print(bins)
```

CLI flags: positional `points` (or `-`), `--mode {square,hex}`, `--cell-size`, `--radius`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
