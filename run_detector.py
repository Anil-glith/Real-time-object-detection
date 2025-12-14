#!/usr/bin/env python3
"""
Simple script to run the object detector with options
"""

from src.detector import ObjectDetector
import sys

def main():
    import logging
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

    logging.info("YOLOv8 Object Detection System")
    logging.info("=" * 40)
    print("\nChoose an option:")
    print("1. Run webcam detection (requires camera)")
    print("2. Run video file detection")
    print("3. Test model loading only")
    print("4. Exit")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        # Initialize and run webcam
        detector = ObjectDetector(model_path='yolov8n.pt', conf_threshold=0.5)
        detector.run_webcam(camera_id=0)
    
    elif choice == "2":
        # Run on video file
        video_path = input("Enter video file path: ").strip()
        output_path = input("Enter output path (optional, press Enter to skip): ").strip()
        detector = ObjectDetector(model_path='yolov8n.pt', conf_threshold=0.5)
        detector.run_video(video_path, output_path if output_path else None)
    
    elif choice == "3":
        # Just test model loading
        print("\nTesting model initialization...")
        detector = ObjectDetector(model_path='yolov8n.pt', conf_threshold=0.5)
        import logging
        logging.info("Model initialized successfully!")
        logging.info(f"Model classes: {detector.model.names}")

    elif choice == "4":
        print("Goodbye!")
        sys.exit(0)

    else:
        print("Invalid choice. Please try again.")
        main()

if __name__ == "__main__":
    main()
