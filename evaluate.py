from ultralytics import YOLO

# Load your trained model
model = YOLO("runs/detect/pothole_detector-2/weights/best.pt")

# Evaluate on the validation set
metrics = model.val(
    data="dataset/Pothole.v1-raw.yolov8/data.yaml",
    split = "test"
)

print("Test mAP50:", metrics.box.map50)
print("Test mAP50-95:", metrics.box.map)
print("Test Precision:", metrics.box.mp)
print("Test Recall:", metrics.box.mr)