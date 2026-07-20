# 🚦 AI Traffic Monitor

A simple full-stack web dashboard that uses YOLOv8 to detect vehicles and pedestrians in traffic images and counts them in real time.

## 📌 What it Does
* Upload any road or traffic image to the web dashboard.
* The Python backend runs the image through `yolov8l.pt` to detect cars, pedestrians, motorcycles, and trucks.
* Draws colored bounding boxes over detected objects and updates the counts/density status on the UI.

## 🛠️ Tech Stack
* **Backend:** Python, FastAPI, OpenCV, PyTorch / Ultralytics (YOLOv8)
* **Frontend:** HTML, CSS, JavaScript (Fetch API)

## 💡 Engineering Notes & Trade-offs
* **Model Selection:** Started with `yolov8n` (Nano), but it missed too many small objects in crowded or high-angle street shots. Upgraded to `yolov8l` (Large) for much higher accuracy.
* **Resolution & Confidence:** Set `imgsz=1080` and `conf=0.20` to better catch overlapping cars and distant pedestrians.
* **CPU Latency:** Since inference runs on a CPU without a GPU, image processing takes about 1-2 seconds per image, so I added a loading state to keep the interface smooth.

## 🚀 How to Run Locally

1. Clone the repository:
   ```bash
   git clone [https://github.com/ShahzaibNabeel/AI-Traffic-Vision.git](https://github.com/ShahzaibNabeel/AI-Traffic-Vision.git)
   cd AI-Traffic-Vision
1.Install Dependencies
pip install fastapi uvicorn ultralytics opencv-python pillow numpy
2.Run the backend server
uvicorn main:app
3.Open index.html in your browser.

