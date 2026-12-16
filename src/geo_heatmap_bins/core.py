"""Hexagonal and square spatial binning for density heatmaps."""

from __future__ import annotations

import math


def square_bins(points, cell_size, weights=None):
    bins = {}
    for i, point in enumerate(points or []):
        x, y = float(point[0]), float(point[1])
        key = (math.floor(x / cell_size), math.floor(y / cell_size))
        weight = float(weights[i]) if weights else 1.0
        entry = bins.setdefault(
            key,
            {
                "col": key[0],
                "row": key[1],
                "count": 0,
                "weight": 0.0,
                "center": [(key[0] + 0.5) * cell_size, (key[1] + 0.5) * cell_size],
            },
        )
        entry["count"] += 1
        entry["weight"] += weight
    return sorted(bins.values(), key=lambda b: (b["row"], b["col"]))


def hex_bin_centers(bbox, radius):
    min_x, min_y, max_x, max_y = (float(v) for v in bbox)
    width = math.sqrt(3) * radius
    x_step = width
    y_step = 1.5 * radius
    centers = []
    row = 0
    y = min_y + radius
    while y <= max_y + radius:
        x_offset = (width / 2) if row % 2 else 0.0
        x = min_x + radius + x_offset
        while x <= max_x + radius:
            centers.append((x, y))
            x += x_step
        y += y_step
        row += 1
    return centers


def hex_bins(points, radius, bbox=None, weights=None):
    pts = [(float(p[0]), float(p[1])) for p in points or []]
    if not pts:
        return []
    bounds = bbox or (
        min(p[0] for p in pts),
        min(p[1] for p in pts),
        max(p[0] for p in pts),
        max(p[1] for p in pts),
    )
    centers = hex_bin_centers(bounds, radius)
    buckets = {center: {"center": center, "count": 0, "weight": 0.0} for center in centers}
    for i, point in enumerate(pts):
        best = min(centers, key=lambda c: (point[0] - c[0]) ** 2 + (point[1] - c[1]) ** 2)
        weight = float(weights[i]) if weights else 1.0
        buckets[best]["count"] += 1
        buckets[best]["weight"] += weight
    return [b for b in buckets.values() if b["count"] > 0]


def normalize_density(bins, key="weight"):
    peak = max((b.get(key, 0) for b in bins or []), default=0)
    return [{**b, "intensity": round(b.get(key, 0) / peak, 6) if peak else 0.0} for b in bins or []]
