#!/usr/bin/env python3
"""
Simple test script to run object detection
"""

from src.detector import ObjectDetector
import cv2
import time

def test_webcam():
    print("Testing webcam detection...")
    detector = ObjectDetector(model_path='yolov8n.pt', conf_threshold=0.5)

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("ERROR: Could not open camera")
        return

    print("Camera opened successfully. Processing 10 frames...")

    for i in range(10):
        ret, frame = cap.read()
        if not ret:
            print(f"ERROR: Could not read frame {i}")
            break

        # Process frame
        annotated_frame = detector.process_frame(frame, draw=True)
        detections = detector.process_frame(frame, draw=False, return_detections=True)

        print(f"Frame {i+1}: {len(detections)} detections")

        # Small delay
        time.sleep(0.1)

    cap.release()
    print("Test completed successfully!")

if __name__ == "__main__":
    test_webcam()