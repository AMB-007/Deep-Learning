# Deep Learning & Computer Vision Notebooks

A collection of hands-on Jupyter notebooks and sample assets exploring **Computer Vision**, **Haar Cascade Face & Eye Detection**, **Optical Character Recognition (OCR)**, and **Face Recognition** using OpenCV, Matplotlib, Tesseract (`pytesseract`), and `face_recognition`.

---

## Repository Structure

```text
Deep Learning/
├── Computer vision/
│   ├── demo.ipynb                 # Image loading, grayscale, binary & Otsu thresholding
│   ├── indi.ipynb                 # OpenCV BGR to Matplotlib RGB conversion
│   ├── bgr_to_rgb.ipynb           # BGR-to-RGB conversion + rectangle, circle, text drawing
│   ├── personal_photo.ipynb       # Bounding box and text annotation on a portrait
│   ├── pratice.ipynb              # Grayscale & binary threshold practice (saves outputs)
│   └── *.jpeg                     # Sample input and generated output images
├── Eye_detection/
│   ├── eye_detection.ipynb        # Eye detection via webcam and video using Haar cascade
│   ├── haarcascade_eye.xml        # Pre-trained OpenCV Haar cascade for eyes
│   └── vid1.mp4, vid2.mp4         # Sample test videos
├── Face detection/
│   ├── data.ipynb                 # Face detection on static image (img4.jpg)
│   ├── pratice.ipynb              # Face detection on static image (img7.jpg)
│   ├── web_cam.ipynb              # Webcam capture with mirrored display
│   ├── rectangleboxweb.ipynb      # Live webcam face detection with bounding boxes
│   ├── external_video.ipynb       # Face detection on recorded video (vid2.mp4)
│   ├── haarcascade_frontalface_default.xml
│   ├── img1.jpg–img5.jpg, img7.jpg # Sample test images
│   └── vid1.mp4, vid2.mp4         # Sample test videos
├── OCR/
│   ├── intro.ipynb                # Tesseract OCR basics (image_to_string & image_to_data)
│   ├── pratice.ipynb              # Confidence filtering (>= 50) and target word matching
│   ├── pratice2.ipynb             # Regex date extraction (dd/mm/yyyy) with bounding boxes
│   ├── resume.ipynb               # Regex email & 10-digit phone extraction from resume
│   ├── keyword_resume.ipynb       # Resume keyword matching against a job description list
│   ├── ocr1.jpeg ... ocr3.jpeg    # Sample OCR input images
│   ├── resume.png, output.png     # Sample resume and output images
│   └── Face_Project/
│       ├── face.ipynb             # Starter notebook importing face_recognition
│       └── note.txt               # Virtual environment, dlib wheel, and package setup notes
├── .gitignore
└── README.md
```

---

## Modules Overview

### 1. Computer Vision (`Computer vision/`)
Covers core OpenCV image operations and visualization:
- **Color spaces:** Converting OpenCV's default `BGR` images to `RGB` (`cv2.cvtColor(..., cv2.COLOR_BGR2RGB)`) for `matplotlib.pyplot.imshow`.
- **Grayscale & Thresholding:** Loading grayscale images (`cv2.IMREAD_GRAYSCALE`), saving processed images (`cv2.imwrite`), and applying `cv2.THRESH_BINARY` and `cv2.THRESH_OTSU`.
- **Drawing & Annotations:** Drawing rectangles (`cv2.rectangle`), circles (`cv2.circle`), and labels (`cv2.putText`).

### 2. Eye Detection (`Eye_detection/`)
- Uses `cv2.CascadeClassifier('haarcascade_eye.xml')` with `detectMultiScale` to detect eyes on a live webcam feed (`cv2.VideoCapture(0)`) and on `vid1.mp4` (press `q` to quit the preview window).

### 3. Face Detection (`Face detection/`)
- Uses `cv2.CascadeClassifier('haarcascade_frontalface_default.xml')` across static images (`data.ipynb`, `pratice.ipynb`), webcam streams (`web_cam.ipynb`, `rectangleboxweb.ipynb`), and video files (`external_video.ipynb`).

### 4. Optical Character Recognition (`OCR/`)
- Extracts text and word-level bounding boxes with **Tesseract OCR** (`pytesseract.image_to_string` and `pytesseract.image_to_data(..., output_type=pytesseract.Output.DICT)`).
- Includes practical mini-projects:
  - Filtering detections by OCR confidence (`conf >= 50`) and counting keyword occurrences (`pratice.ipynb`).
  - Extracting dates via regex (`pratice2.ipynb`).
  - Parsing contact details (email and phone numbers) from a resume (`resume.ipynb`).
  - Scoring and highlighting resume skills against a target keyword list (`keyword_resume.ipynb`).

---

## Setup & Prerequisites

### Core Packages (Computer Vision, Face/Eye Detection, OCR)
```bash
pip install opencv-python matplotlib pytesseract jupyter
```

- **Tesseract OCR Engine (Windows):** The OCR notebooks point `pytesseract.pytesseract.tesseract_cmd` to:
  ```python
  r"C:\Program Files\Tesseract-OCR\tesseract.exe"
  ```
  Install Tesseract OCR locally or update that path if your installation directory differs.

### `OCR/Face_Project` Environment (`dlib` & `face-recognition`)
Follow [OCR/Face_Project/note.txt](OCR/Face_Project/note.txt) to create a local virtual environment (excluded from Git via `.gitignore`):

```powershell
cd OCR/Face_Project
python -m venv .venv
.venv\Scripts\activate

pip install numpy pandas seaborn matplotlib scikit-learn opencv-python==4.12.0.8 cmake
# Install the matching Windows dlib wheel for Python 3.11 before face-recognition:
python -m pip install "<path-to>\dlib-19.24.1-cp311-cp311-win_amd64.whl"
pip install face-recognition
```

---

## Running the Notebooks

Because the notebooks reference sample images, XML cascades, and videos with relative filenames (e.g., `'face.jpeg'`, `'haarcascade_frontalface_default.xml'`, `'resume.png'`), launch Jupyter from inside each topic's folder (or set that folder as the notebook working directory) before running cells.
