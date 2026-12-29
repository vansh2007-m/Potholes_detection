from ultralytics import YOLO
import argparse

parser = argparse.ArgumentParser(description="Pothole Detection")
parser.add_argument("--source", required=True, help="Path to input image")
args = parser.parse_args()

model = YOLO("best.pt")

results = model.predict(
    source=args.source,
    save=True,
    conf=0.25
)

print("Prediction completed!")
