"""CLI for geo-heatmap-bins."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import hex_bins, normalize_density, square_bins


def build_parser():
    p = argparse.ArgumentParser(
        prog="geo-heatmap-bins", description="Bin points into heatmap cells."
    )
    p.add_argument(
        "points",
        nargs="?",
        default="-",
        type=Path,
        help="JSONL {x, y, weight?} points (demo if omitted)",
    )
    p.add_argument("--mode", choices=["square", "hex"], default="square")
    p.add_argument("--cell-size", type=float, default=1.0)
    p.add_argument("--radius", type=float, default=1.0)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if str(args.points) == "-":
            points = [(0.1, 0.1), (0.2, 0.2), (5.0, 5.0)]
            weights = None
        else:
            rows = [
                json.loads(line)
                for line in args.points.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            points = [(r["x"], r["y"]) for r in rows]
            weights = [r.get("weight") for r in rows]
        if args.mode == "square":
            bins = square_bins(points, args.cell_size, weights=weights)
        else:
            bins = hex_bins(points, args.radius, weights=weights)
        result = normalize_density(bins)
        print(
            json.dumps(result, indent=2)
            if args.json
            else f"bins={len(result)} peak_intensity="
            f"{max((b['intensity'] for b in result), default=0)}"
            f"{max((b['intensity'] for b in result), default=0)}"
        )
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
