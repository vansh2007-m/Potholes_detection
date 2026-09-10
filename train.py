from ultralytics import YOLO

# Load a pretrained YOLO detection model
model = YOLO("yolo26n.pt")

# Train the model on your pothole dataset
results = model.train(
    data="dataset/Pothole.v1-raw.yolov8/data.yaml",
    epochs=50,
    imgsz=640,
    batch=8,
    name="pothole_detector"
)