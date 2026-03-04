# 🧠 Face Detection & Anonymization System

A real-time Face Detection and Privacy Protection system built using **Python, OpenCV, and MediaPipe**.

This project detects human faces in images and live video streams and applies anonymization (blur) to protect identity.

---

## 🚀 Features

- 🔍 Face detection in static images  
- 🎥 Real-time face detection in video streams  
- 📱 Support for mobile IP camera (DroidCam / IP Webcam)  
- 🔒 Face anonymization using blur  
- ⚡ Fast processing using MediaPipe  

---

## 🛠 Tech Stack

- Python 3.x
- OpenCV
- MediaPipe
- NumPy

---

## 📂 Project Structure

FaceDetection/
│
├── image_face_detect.py
├── video_face_detect.py
├── female.png
├── face_blurred.png
├── requirements.txt
├── .gitignore
└── README.md

---

## ⚙ Installation

### 1️⃣ Clone the Repository

git clone https://github.com/code-rh11Reyhan/FaceDetection.git  
cd FaceDetection

---

### 2️⃣ Create Virtual Environment (Recommended)

python -m venv .venv

Activate:

Windows:
.venv\Scripts\activate

Mac/Linux:
source .venv/bin/activate

---

### 3️⃣ Install Dependencies

pip install -r requirements.txt

---

## 🖼 Run Image Face Detection

python image_face_detect.py

---

## 🎥 Run Video Face Detection

python video_face_detect.py

---

## 📱 Using Mobile IP Camera

1. Install DroidCam or IP Webcam on your phone  
2. Connect your phone and PC to the same WiFi network  
3. Update the IP address inside `video_face_detect.py`

Example:

DEVICE_URL = "192.168.1.18"  
PORT = "4747"

4. Run the video script  

---

## ⚠ Common Issues

### NumPy Compatibility Error

If MediaPipe throws a NumPy error:

pip install "numpy<2"

### Blur Crash ( !_src.empty() )

Ensure bounding box coordinates are clamped within frame boundaries before applying blur.

---

## 🎯 Applications

- Privacy-focused CCTV systems  
- Secure video conferencing  
- AI preprocessing pipelines  
- Hackathon computer vision projects  
- Smart surveillance systems  

---

## 🔮 Future Improvements

- Pixelation anonymization mode  
- Automatic saving of anonymized videos  
- FPS counter display  
- Face recognition module  
- Web deployment using Flask or FastAPI  

---

## 👨‍💻 Author

**Reyhan Hozaifa**  
GitHub: https://github.com/code-rh11Reyhan  
Computer Vision & AI Enthusiast