from __future__ import annotations

import argparse
from pathlib import Path

import cv2
import numpy as np

from src.watershed_segmenter import read_rgb_image, save_outputs, watershed_segmentation


def generate_demo_image(path: str | Path) -> None:
    canvas = np.zeros((400, 600, 3), dtype=np.uint8)

    cv2.ellipse(canvas, (200, 200), (120, 80), 20, 0, 360, (180, 180, 180), -1)
    cv2.ellipse(canvas, (320, 220), (130, 75), -30, 0, 360, (210, 210, 210), -1)
    cv2.circle(canvas, (430, 130), 60, (160, 160, 160), -1)
    cv2.rectangle(canvas, (100, 260), (240, 360), (200, 200, 200), -1)

    noise = np.random.normal(0, 8, canvas.shape).astype(np.int16)
    noisy = np.clip(canvas.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    cv2.imwrite(str(path), noisy)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Simple watershed segmentation project for university evaluation."
    )
    parser.add_argument(
        "--image",
        type=str,
        default="demo_input.png",
        help="Path to input image.",
    )
    parser.add_argument(
        "--out-dir",
        type=str,
        default="outputs",
        help="Directory to save segmentation results.",
    )
    parser.add_argument(
        "--generate-demo",
        action="store_true",
        help="Generate a synthetic demo image before running segmentation.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    image_path = Path(args.image)

    if args.generate_demo:
        generate_demo_image(image_path)
        print(f"Demo image generated at: {image_path.resolve()}")

    image_rgb = read_rgb_image(image_path)
    outputs = watershed_segmentation(image_rgb)
    save_outputs(outputs, args.out_dir)

    object_count = int(np.max(outputs.markers)) - 1
    object_count = max(object_count, 0)
    print(f"Segmentation complete. Estimated objects: {object_count}")
    print(f"Results saved in: {Path(args.out_dir).resolve()}")


if __name__ == "__main__":
    main()
