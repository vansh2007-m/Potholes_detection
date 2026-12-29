from pathlib import Path
from ultralytics import YOLO
import argparse

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "best.pt"

parser = argparse.ArgumentParser(description="Pothole Detection")
parser.add_argument("--source", required=True, help="Path to input image")
args = parser.parse_args()

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

if not Path(args.source).exists():
    raise FileNotFoundError(f"Image not found: {args.source}")

model = YOLO(str(MODEL_PATH))

results = model.predict(
    source=args.source,
    save=True,
    conf=0.25
)

print("Prediction completed successfully!")
