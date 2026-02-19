from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np


@dataclass
class SegmentationOutputs:
    binary_mask: np.ndarray
    distance_map: np.ndarray
    markers: np.ndarray
    boundaries_overlay: np.ndarray


def read_rgb_image(image_path: str | Path) -> np.ndarray:
    image = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
    if image is None:
        raise FileNotFoundError(f"Cannot read image: {image_path}")
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


def watershed_segmentation(image_rgb: np.ndarray) -> SegmentationOutputs:
    gray = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    _, binary = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    kernel = np.ones((3, 3), np.uint8)
    opening = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel, iterations=2)

    sure_bg = cv2.dilate(opening, kernel, iterations=3)
    dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
    _, sure_fg = cv2.threshold(
        dist_transform,
        0.4 * dist_transform.max(),
        255,
        0,
    )
    sure_fg = sure_fg.astype(np.uint8)
    unknown = cv2.subtract(sure_bg, sure_fg)

    _, markers = cv2.connectedComponents(sure_fg)
    markers = markers + 1
    markers[unknown == 255] = 0

    bgr_image = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
    markers = cv2.watershed(bgr_image, markers)

    overlay = image_rgb.copy()
    overlay[markers == -1] = [255, 0, 0]

    return SegmentationOutputs(
        binary_mask=opening,
        distance_map=dist_transform,
        markers=markers,
        boundaries_overlay=overlay,
    )


def save_outputs(outputs: SegmentationOutputs, out_dir: str | Path) -> None:
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    cv2.imwrite(str(out_path / "binary_mask.png"), outputs.binary_mask)

    distance_norm = cv2.normalize(outputs.distance_map, None, 0, 255, cv2.NORM_MINMAX)
    cv2.imwrite(str(out_path / "distance_map.png"), distance_norm.astype(np.uint8))

    # Convert markers to positive values for visualization.
    marker_vis = outputs.markers.copy().astype(np.int32)
    marker_vis[marker_vis < 0] = 0
    marker_vis = cv2.normalize(marker_vis, None, 0, 65535, cv2.NORM_MINMAX)
    cv2.imwrite(str(out_path / "markers.png"), marker_vis.astype(np.uint16))

    overlay_bgr = cv2.cvtColor(outputs.boundaries_overlay, cv2.COLOR_RGB2BGR)
    cv2.imwrite(str(out_path / "segmentation_overlay.png"), overlay_bgr)
