# YOLOv8 Number Plate Recognition

This project implements a license plate detection and recognition system using YOLOv8 and OCR (Tesseract).

## Features
- YOLOv8 for plate detection
- Pytesseract OCR for character recognition
- Optimized for Raspberry Pi or PC

## Requirements
- Python 3.8+
- OpenCV
- Ultralytics YOLO (`pip install ultralytics`)
- pytesseract (`pip install pytesseract`)
- Tesseract-OCR installed on system

## Run the Project
1. Place an image named `test_car.jpg` in the project directory.
2. Replace `best.pt` with your custom YOLOv8 trained weights.
3. Run: `python main.py`