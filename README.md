# Watershed Algorithm for Image Segmentation of Complex Shapes

This is a simplified, individual-level Python project suitable for university evaluation.
It demonstrates marker-based watershed segmentation to separate touching or overlapping shapes.

## Project Objective

- Apply the watershed algorithm for image segmentation.
- Show all main stages used in practical segmentation:
  - preprocessing
  - foreground/background extraction
  - marker creation
  - watershed transform
  - result visualization

## Project Structure

```text
watershed-complex-shapes/
  main.py
  requirements.txt
  README.md
  src/
    watershed_segmenter.py
  outputs/                # generated after run
```

## Requirements

- Python 3.9+
- Packages listed in `requirements.txt`

Install:

```bash
pip install -r requirements.txt
```

## How to Run

### Option 1: Run on your own image

```bash
python main.py --image path/to/image.png --out-dir outputs
```

### Option 2: Generate built-in demo image and segment it

```bash
python main.py --generate-demo --image demo_input.png --out-dir outputs
```

## Outputs

The script saves:

- `binary_mask.png` - cleaned foreground mask
- `distance_map.png` - distance transform used for marker logic
- `markers.png` - marker labels for watershed seeds
- `segmentation_overlay.png` - original image with watershed boundaries in red

## Method Summary

1. Convert RGB image to grayscale and denoise with Gaussian blur.
2. Apply Otsu thresholding and morphological opening to reduce noise.
3. Compute:
   - sure background (dilation)
   - sure foreground (distance transform threshold)
4. Use connected components to build markers.
5. Run `cv2.watershed` and draw boundaries.

## Notes for Evaluation Report

You can include these points in your report:

- Why watershed is useful for touching objects.
- Effect of distance-transform threshold on separation quality.
- Limitation: weak contrast can reduce segmentation quality.
- Future improvements: adaptive preprocessing, edge-aware markers, quantitative metrics (IoU, Dice).
# Watershed algorithm for image segmentation of complex shapes

An end-to-end Python project for robust instance segmentation of complex and touching shapes using a marker-based watershed algorithm.

## Why this project exists

Simple thresholding fails when objects overlap or have irregular boundaries. This project combines:

- Contrast-aware preprocessing
- Marker extraction from distance transform and local maxima
- Gradient-constrained watershed flooding
- Shape-aware postprocessing filters
- Quantitative region metrics and optional mask evaluation

## Features

- **Configurable pipeline** via dataclass settings
- **Single-image and batch segmentation** from a command-line interface
- **Intermediate artifact export** (binary masks, markers, gradient maps, overlays)
- **Synthetic complex-shape generator** for reproducible experiments
- **Evaluation utilities** (IoU, Dice, object precision/recall for instance masks)
- **Region-level analytics** (area, eccentricity, solidity, perimeter, bounding boxes)

## Project structure

```text
watershed-complex-shapes/
  src/watershed_segmentation/
    cli.py
    config.py
    io_utils.py
    markers.py
    metrics.py
    pipeline.py
    postprocessing.py
    preprocessing.py
    synthetic.py
    visualization.py
  tests/test_pipeline.py
  examples/run_demo.py
  requirements.txt
  pyproject.toml
```

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Usage

### 1) Segment a single image

```bash
watershed-segment segment \
  --image path/to/input.png \
  --out-dir outputs/run_01 \
  --save-intermediates
```

### 2) Segment a folder in batch

```bash
watershed-segment batch \
  --input-dir path/to/images \
  --out-dir outputs/batch_run \
  --pattern "*.png" \
  --save-intermediates
```

### 3) Generate synthetic complex-shape samples

```bash
watershed-segment generate \
  --out-dir data/synthetic \
  --count 20 \
  --width 512 \
  --height 512 \
  --seed 11
```

### 4) Evaluate prediction mask against a ground-truth mask

```bash
watershed-segment evaluate \
  --pred-mask outputs/run_01/labels.png \
  --gt-mask data/ground_truth/labels.png \
  --out-json outputs/run_01/eval.json
```

## Output artifacts

For each image, the pipeline can write:

- `labels.png`: instance-labeled mask (uint16)
- `binary_mask.png`: foreground candidate mask
- `markers.png`: marker map used by watershed
- `gradient.png`: gradient magnitude image
- `overlay.png`: segmentation boundaries over RGB image
- `summary.json`: object statistics and pipeline metadata

## Notes for complex shape segmentation

- If touching objects are under-separated, increase `min_distance_between_peaks`.
- If weak edges cause leakage, increase `gradient_sobel_weight`.
- If small false positives remain, increase `min_object_area`.
- If holes inside objects are valid shape traits, disable `fill_holes`.

## Quick demo script

```bash
python examples/run_demo.py
```

This script generates a synthetic image, runs segmentation, and saves visual diagnostics in `demo_outputs/`.

## Testing

```bash
pytest -q
```

## License

MIT
