# Image Difference Detector

A Python project for detecting differences between two images using block-based image comparison.

## Overview

This project compares two images by dividing them into small blocks and calculating the difference between corresponding blocks. Blocks with significant differences are detected and highlighted in the second image.

The project can serve as a foundation for further development in image analysis and real-time motion detection.

## Requirements

- Python
- NumPy
- Matplotlib
- Pillow

## Installation

Install the required libraries:

```bash
pip install numpy matplotlib pillow
```

## Usage

Set the paths of the two input images in the Python file and run:

```bash
python image-difference-detector.py
```

The program compares the images and displays the detected differences.

## Features

- Block-based image comparison
- Detection of significant image differences
- Visualization of detected differences
- Simple foundation for further image analysis
