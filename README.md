\# 🚦 AI Traffic Telemetry \& Vision Dashboard



An end-to-end computer vision application that processes urban traffic visual feeds, detects multiple object classes (cars, pedestrians, motorcycles, trucks) using \*\*YOLOv8 Large\*\*, and streams real-time telemetry to an interactive web dashboard.



\---



\## 🎯 Key Features



\* \*\*Microservice Architecture:\*\* Built with a decoupled \*\*FastAPI\*\* backend communicating asynchronously with a client-side dashboard over HTTP.

\* \*\*Deep Learning Pipeline:\*\* Leverages \*\*YOLOv8 Large\*\* (43M+ parameters) for high-accuracy object detection.

\* \*\*Perspective \& Resolution Optimization:\*\* Configured with custom inference resolution (`imgsz=1080`) and tuned confidence thresholds (`conf=0.20`) to accurately resolve dense crowd occlusion and diagonal bird's-eye angles.

\* \*\*On-the-Fly Image Annotation:\*\* Uses \*\*OpenCV\*\* data transformation layers to dynamically draw spatial bounding boxes and encode processed frames into Base64 for web rendering.

\* \*\*Modern Telemetry UI:\*\* Glassmorphism dark-mode interface featuring dynamic metrics bars and automated grid state calculation.



\---



\## 🛠️ Tech Stack



\* \*\*Backend:\*\* Python 3.14, FastAPI, Uvicorn

\* \*\*Computer Vision / ML:\*\* Ultralytics YOLOv8, OpenCV, NumPy, Pillow

\* \*\*Frontend:\*\* HTML5, Modern CSS3 (Glassmorphism), Vanilla JavaScript (Fetch API)



\---



\## 🚀 Getting Started



\### 1. Prerequisites

Ensure you have Python installed on your system.



\### 2. Installation \& Setup

Clone the repository and navigate into the project directory:

```bash

git clone \[https://github.com/YOUR\_GITHUB\_USERNAME/AI-Traffic-Vision.git](https://github.com/YOUR\_GITHUB\_USERNAME/AI-Traffic-Vision.git)

cd AI-Traffic-Vision

