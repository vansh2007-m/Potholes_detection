# 🚧 Pothole Detection & Road Damage Analysis

A computer vision project that uses YOLO object detection to automatically
detect potholes in road images and localize them using bounding boxes and
confidence scores.

The model was trained on a labeled pothole dataset and evaluated on a
held-out test set. It was also tested on previously unseen real-world
road images to examine its generalization ability.

---

## 📌 Project Overview

Potholes are a common road-safety and infrastructure problem. Manual
inspection of roads can be time-consuming and difficult to scale.

This project explores the use of deep learning and computer vision to
automatically identify potholes from road images.

Given an input road image, the model:

1. Detects potholes.
2. Draws bounding boxes around detected potholes.
3. Assigns a confidence score to each detection.
4. Returns the detected pothole locations.

---

## 🎯 Objectives

- Build an object detection model for pothole detection.
- Train a YOLO model on a labeled pothole dataset.
- Evaluate the model using standard object detection metrics.
- Test the model on previously unseen images.
- Analyze failure cases and identify limitations.
- Create a reusable trained model for future deployment.

---

## 🧠 Model

**Model:** YOLO object detection

**Task:** Object Detection

**Class:**
- Pothole

The model predicts the location of potholes using bounding boxes and
provides a confidence score for each detection.

---

## 📂 Dataset

The project uses a labeled pothole dataset containing road images with
bounding-box annotations.

The dataset is divided into:

- Training set
- Validation set
- Test set

The dataset is used only for model development and evaluation. The complete
dataset is not included in this repository.
---
## 🔄 ML Pipeline

---text
Road Images
     ↓
Dataset Preparation
     ↓
Bounding Box Annotations
     ↓
Train / Validation / Test Split
     ↓
YOLO Model Training
     ↓
Validation
     ↓
Test Set Evaluation
     ↓
Unseen Image Testing
     ↓
Failure Case Analysis

---

## ⚠️ Failure Cases & Limitations

Although the model performs well on many road images, some challenging
conditions can result in false-positive or missed detections.

### 1. Road Cracks and Damaged Surfaces

The model can occasionally confuse road cracks and heavily damaged
pavement with potholes, resulting in false-positive detections.

<img width="1920" height="1020" alt="img-82_jpg rf 851a545b1b004e7303844e4779d3272c jpg - Potholes Detection - Visual Studio Code 10-09-2026 22_46_01" src="https://github.com/user-attachments/assets/79a20355-dd10-4b4d-92e0-7872caad302f" />

![Failure Case - Road Cracks](results/failure_case_cracks.jpg)

### 2. Small or Distant Potholes

Potholes that occupy only a small region of the image, particularly those
far from the camera, may be missed by the model.

<img width="1920" height="1020" alt="img-82_jpg rf 851a545b1b004e7303844e4779d3272c jpg - Potholes Detection - Visual Studio Code 10-09-2026 22_44_20" src="https://github.com/user-attachments/assets/6b450db3-8609-44a1-8bb7-70dd64174c02" />


![Failure Case - Distant Potholes](results/failure_case_distant.jpg)

### Other Limitations

Performance can also vary depending on:

- Lighting conditions
- Camera angle
- Image quality
- Road surface
- Pothole size
- Distance from the camera


