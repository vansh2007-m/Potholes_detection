from ultralytics import YOLO

model = YOLO("runs/detect/pothole_detector-2/weights/best.pt")

results = model.predict(
    source="D:\Screenshot 2026-09-10 150537.png",
    conf=0.25,
    save=True
)

print("Prediction completed.")