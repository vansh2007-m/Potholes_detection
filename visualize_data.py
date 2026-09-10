from ultralytics import YOLO

# Load a pretrained YOLO model
model = YOLO("yolo26n.pt")

# Validate the dataset
model.val(data="dataset/Pothole.v1-raw.yolov8/data.yaml")