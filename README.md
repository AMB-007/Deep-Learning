# Deep Learning & Computer Vision

Practical computer vision, real-time detection, and optical character recognition (OCR) implementations built with Python, OpenCV, Tesseract, and `face_recognition`.

---

## Skills & Tech Stack

### Core Domains
![Computer Vision](https://img.shields.io/badge/Computer_Vision-0A66C2?style=for-the-badge)
![Image Processing](https://img.shields.io/badge/Image_Processing-0277BD?style=for-the-badge)
![Face Detection](https://img.shields.io/badge/Face_Detection-7B1FA2?style=for-the-badge)
![Eye Detection](https://img.shields.io/badge/Eye_Detection-512DA8?style=for-the-badge)
![OCR & Document Parsing](https://img.shields.io/badge/OCR_%26_Document_Parsing-00796B?style=for-the-badge)

### Tools & Libraries
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Tesseract OCR](https://img.shields.io/badge/Tesseract_OCR-00897B?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Haar Cascades](https://img.shields.io/badge/Haar_Cascades-6A1B9A?style=for-the-badge)
![Regex](https://img.shields.io/badge/Regex-455A64?style=for-the-badge)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-3776AB?style=for-the-badge)
![dlib](https://img.shields.io/badge/dlib-2E7D32?style=for-the-badge)
![face_recognition](https://img.shields.io/badge/face__recognition-D84315?style=for-the-badge)

---

## Overview

This repository brings together focused Jupyter notebooks and visual test assets covering foundational and applied computer vision workflows:

| Module | Focus Area | Key Techniques |
| :--- | :--- | :--- |
| **Computer Vision** | Image processing & annotation | `BGR` to `RGB` conversion, grayscale conversion, binary & Otsu thresholding, shape/text overlays |
| **Eye Detection** | Real-time & recorded video tracking | OpenCV Haar Cascade classifier (`haarcascade_eye.xml`) on webcam streams and video files |
| **Face Detection** | Multi-source face localization | Haar Cascade frontal face detection across static images, live webcams, and recorded video |
| **OCR & Information Extraction** | Text recognition & document parsing | `pytesseract` text extraction, confidence filtering, bounding boxes, regex date/contact parsing, and resume-to-JD skill matching |
| **Face Recognition** | Face encoding & webcam matching | Loading reference faces, extracting `face_locations` & `face_encodings` with `dlib`/`face_recognition`, and live webcam capture |
| **Attendance System** | Automated face attendance logging | Real-time webcam face matching (`face_distance < 0.50`), bounding boxes, and CSV timestamp logging (`student.csv`) |

---

## Getting Started

### Prerequisites
- Python 3.x (Python 3.11 recommended for the `dlib` wheel in `Face_Project` and `Attendence_project`)
- Jupyter Notebook / JupyterLab
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) installed locally (OCR notebooks reference `C:\Program Files\Tesseract-OCR\tesseract.exe` on Windows)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/AMB-007/Deep-Learning.git
   cd Deep-Learning
   ```

2. **Install core dependencies**
   ```bash
   pip install opencv-python matplotlib pytesseract jupyter
   ```

3. **Optional: Set up the Face Recognition / Attendance environment**
   ```powershell
   cd Face_Project   # or cd Attendence_project
   python -m venv .venv
   .venv\Scripts\activate

   pip install numpy==1.24.4 pandas seaborn matplotlib scikit-learn opencv-python==4.12.0.8 cmake
   python -m pip install "<path-to>\dlib-19.24.1-cp311-cp311-win_amd64.whl"
   pip install face-recognition
   ```

---

## Usage

Open the notebooks from within their respective module folder so relative paths to sample images, videos, and Haar cascade XML files resolve correctly:

```bash
jupyter notebook
```

For webcam and video detection notebooks, press **`q`** to close the OpenCV display window cleanly.
