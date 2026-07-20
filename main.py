from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from ultralytics import YOLO
import cv2
import numpy as np
from PIL import Image
import io
import base64

app = FastAPI()

# Enable CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the Large model
model = YOLO("yolov8l.pt") 

@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    # 1. Read and decode the incoming image
    request_object_content = await file.read()
    image_pil = Image.open(io.BytesIO(request_object_content)).convert("RGB")
    opencv_image = cv2.cvtColor(np.array(image_pil), cv2.COLOR_RGB2BGR)

    # 2. Run Inference with upgraded settings (Higher Res + Lower Confidence)
    results = model(opencv_image, imgsz=1080, conf=0.20)
    
    # 3. Extract standard counts
    detections = []
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        label = model.names[class_id]
        detections.append(label)

    car_count = detections.count("car")
    person_count = detections.count("person")
    motorcycle_count = detections.count("motorcycle")
    truck_count = detections.count("truck")

    total_vehicles = car_count + motorcycle_count + truck_count
    
    status = "Normal Flow"
    if total_vehicles > 5 or person_count > 15:
        status = "High Density / Crowd Warning!"

    # 4. DRAW BOXES ON THE IMAGE
    # Use YOLO's built-in plot tool to create an image containing the detection boxes
    plotted_image = results[0].plot()
    
    # 5. Convert the plotted image back to Base64 to send to the browser
    _, buffer = cv2.imencode('.jpg', plotted_image)
    base64_image = base64.b64encode(buffer).decode('utf-8')

    # Return structured data AND the processed image
    return {
        "status": status,
        "counts": {
            "cars": car_count,
            "pedestrians": person_count,
            "motorcycles": motorcycle_count,
            "trucks": truck_count
        },
        "processed_image": f"data:image/jpeg;base64,{base64_image}"
    }