# Project Report
## Watershed Algorithm for Image Segmentation of Complex Shapes

**Student Name:** Advait Thakar  
**Roll Number:** [Your Roll Number]  
**Department / Program:** [Your Department]  
**Course Name:** [Course Title]  
**Faculty Name:** [Faculty Name]  
**Submission Date:** [DD/MM/YYYY]  

---

## 1. Abstract

This project implements a marker-based watershed algorithm in Python to segment complex and partially overlapping shapes in images. The main objective is to study how classical image processing can separate touching objects where simple thresholding often fails. The implementation uses OpenCV and NumPy and follows a clear pipeline: grayscale conversion, Gaussian denoising, Otsu thresholding, morphological refinement, foreground/background extraction, connected-component marker generation, and watershed transformation. The output includes intermediate maps such as binary masks, distance transforms, and marker images, along with a final overlay showing object boundaries. Experimental observation on synthetic shape images shows that the approach successfully separates most connected objects and provides clear region boundaries. The project demonstrates practical understanding of segmentation fundamentals and highlights how marker quality strongly affects watershed performance. Overall, the method is effective for moderately noisy images and suitable as a baseline for further research-oriented improvements.

---

## 2. Introduction

### 2.1 Background
Image segmentation is the process of dividing an image into meaningful regions so that objects can be analyzed independently. It is a foundational step in many applications such as medical imaging, autonomous systems, industrial inspection, and document analysis.

### 2.2 Problem Statement
When objects touch or overlap, direct thresholding merges them into one connected region. This project addresses the problem of separating such connected shapes by using marker-controlled watershed segmentation.

### 2.3 Objective
- Implement watershed segmentation using Python and OpenCV.
- Generate markers using distance-transform-based foreground extraction.
- Produce interpretable intermediate outputs for analysis.
- Evaluate segmentation behavior on complex synthetic shapes.

---

## 3. Methodology

### 3.1 Tools and Technologies
- Python 3
- OpenCV (`opencv-python`)
- NumPy

### 3.2 Workflow
The implemented pipeline is:
1. Read an RGB image.
2. Convert to grayscale and apply Gaussian blur.
3. Perform Otsu thresholding to create an initial binary mask.
4. Apply morphological opening to remove small noise.
5. Compute:
   - sure background via dilation,
   - sure foreground via distance transform thresholding.
6. Derive unknown region as difference between background and foreground.
7. Use connected components to generate watershed markers.
8. Run `cv2.watershed` and draw final boundaries in red on the input image.

### 3.3 Algorithm Notes
The watershed algorithm treats pixel intensities as a topographic surface. Flooding starts from marker seeds (local minima or predefined regions), and dams are formed where regions meet. These dams represent boundaries between segmented objects.

---

## 4. Implementation Details

### 4.1 Project Structure
```text
watershed-complex-shapes/
  main.py
  src/watershed_segmenter.py
  requirements.txt
  README.md
  REPORT_TEMPLATE.md
  REPORT_SAMPLE.md
```

### 4.2 Key Functions
- `generate_demo_image()` in `main.py`: creates synthetic overlapping shapes for quick testing.
- `watershed_segmentation()` in `src/watershed_segmenter.py`: runs complete segmentation pipeline.
- `save_outputs()` in `src/watershed_segmenter.py`: stores intermediate and final outputs.

### 4.3 Input and Output
**Input:** User-provided image or generated demo image.  
**Output files:**
- `binary_mask.png`
- `distance_map.png`
- `markers.png`
- `segmentation_overlay.png`

---

## 5. Results and Analysis

### 5.1 Experimental Setup
- Input type: synthetic grayscale-like shapes with overlap and mild Gaussian noise.
- Approximate image size: 400 x 600 (demo mode).
- Command used:

```bash
python main.py --generate-demo --image demo_input.png --out-dir outputs
```

### 5.2 Observations
- The algorithm successfully separates most touching objects.
- Boundaries are visibly marked in red and are easy to interpret.
- Morphological opening reduces small noise components before marker creation.
- In highly merged regions, a few objects may remain under-separated.

### 5.3 Result Figures
Include the following in final submission:
1. Input image (`demo_input.png`)
2. Binary foreground (`binary_mask.png`)
3. Marker/Distance representation (`markers.png` or `distance_map.png`)
4. Final segmentation overlay (`segmentation_overlay.png`)

### 5.4 Discussion
The quality of segmentation depends strongly on foreground markers. If foreground seeds are too few, multiple objects merge; if too many, over-segmentation can occur. The chosen threshold factor (`0.4 * max(distance)`) works reasonably for the tested synthetic samples, but real-world images may require parameter tuning.

---

## 6. Limitations

- Parameter sensitivity across different image domains.
- Performance drops for low-contrast boundaries.
- No quantitative metric (e.g., IoU/Dice) included in current minimal version.
- Real-world textured backgrounds can introduce false regions.

---

## 7. Future Scope

- Add automatic parameter tuning for threshold and morphology.
- Integrate adaptive preprocessing (CLAHE or bilateral denoising).
- Include quantitative evaluation metrics (IoU, Dice, precision, recall).
- Extend to real datasets (medical scans, microscopy, satellite images).

---

## 8. Conclusion

This project presents a clean and practical implementation of marker-based watershed segmentation for complex shapes. The pipeline demonstrates how classical image processing techniques can effectively separate touching objects using foreground/background reasoning and connected-component markers. The generated intermediate outputs make the method easy to understand and suitable for academic demonstration. While the current implementation is intentionally simple and lightweight, it captures all critical steps of watershed-based segmentation. The project thus serves as a strong educational baseline and can be extended in future work with adaptive preprocessing and quantitative evaluation for improved robustness on real-world images.

---

## 9. References

1. OpenCV Documentation, "Image Segmentation with Watershed Algorithm."  
   https://docs.opencv.org/
2. S. Beucher and C. Lantuéjoul, "Use of Watersheds in Contour Detection," International Workshop on Image Processing, 1979.
3. R. C. Gonzalez and R. E. Woods, *Digital Image Processing*, Pearson.

---

## 10. Appendix

### A. Run Command
```bash
python main.py --generate-demo --image demo_input.png --out-dir outputs
```

### B. Minimum Requirement Installation
```bash
pip install -r requirements.txt
```

### C. Files to Submit (Recommended)
- Source code folder
- `README.md`
- `REPORT_SAMPLE.md` (edited with your details)
- Output screenshots from `outputs/`
