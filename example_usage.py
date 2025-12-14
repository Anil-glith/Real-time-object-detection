#!/usr/bin/env python3
"""
Example script demonstrating programmatic usage of the Object Detection System
"""

from src.detector import ObjectDetector
import cv2


def example_basic_detection():
    """Basic detection example"""
    print("Example 1: Basic Detection")
    print("-" * 40)
    
    # Initialize detector
    detector = ObjectDetector(
        model_path='yolov8n.pt',
        conf_threshold=0.5
    )
    
    # Load an image
    image_path = "path/to/your/image.jpg"  # Replace with actual path
    frame = cv2.imread(image_path)
    
    if frame is not None:
        # Process frame
        annotated_frame = detector.process_frame(frame, draw=True)
        
        # Display or save
        cv2.imshow("Detection", annotated_frame)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("⚠️  Image not found. Please update image_path")


def example_with_features():
    """Example with advanced features"""
    print("\nExample 2: Advanced Features")
    print("-" * 40)
    
    # Initialize detector
    detector = ObjectDetector(
        model_path='yolov8n.pt',
        conf_threshold=0.6,
        device='cuda'  # Use GPU if available
    )
    
    # Enable object counting
    detector.enable_object_counting(True)
    
    # Add detection zone
    detector.add_zone(
        name="Restricted Area",
        coordinates=(100, 100, 500, 400),
        trigger_classes=['person', 'car'],
        active=True
    )
    
    # Enable alerts
    detector.enable_alert('person', sound=True, log=True)
    detector.enable_alert('car', sound=True, log=True)
    
    # Enable saving
    detector.enable_save_detections(enabled=True, interval=10)
    
    # Run on webcam
    print("Starting webcam detection with all features...")
    detector.run_webcam(camera_id=0, show_fps=True, show_stats=True)


def example_get_detections():
    """Example of getting detection data"""
    print("\nExample 3: Getting Detection Data")
    print("-" * 40)
    
    detector = ObjectDetector(model_path='yolov8n.pt')
    
    # Load image
    image_path = "path/to/your/image.jpg"  # Replace with actual path
    frame = cv2.imread(image_path)
    
    if frame is not None:
        # Get both annotated frame and detections
        annotated_frame, detections = detector.process_frame(
            frame,
            draw=True,
            return_detections=True
        )
        
        # Process detections
        print(f"Found {len(detections)} objects:")
        for i, det in enumerate(detections, 1):
            print(f"  {i}. {det['class']} (confidence: {det['confidence']:.2f})")
            print(f"     BBox: {det['bbox']}")
        
        # Or get just detections without drawing
        detections_only = detector.process_frame(
            frame,
            draw=False,
            return_detections=True
        )
        print(f"\nTotal detections: {len(detections_only)}")


def example_video_processing():
    """Example of processing video file"""
    print("\nExample 4: Video Processing")
    print("-" * 40)
    
    detector = ObjectDetector(
        model_path='yolov8m.pt',  # Use medium model for better accuracy
        conf_threshold=0.5
    )
    
    # Process video
    input_video = "path/to/input.mp4"  # Replace with actual path
    output_video = "path/to/output.mp4"  # Replace with actual path
    
    detector.run_video(
        video_path=input_video,
        output_path=output_video,
        show_fps=True,
        show_stats=True
    )


def example_custom_configuration():
    """Example with custom configuration"""
    print("\nExample 5: Custom Configuration")
    print("-" * 40)
    
    # Use larger model for better accuracy
    detector = ObjectDetector(
        model_path='yolov8l.pt',  # Large model
        conf_threshold=0.7,  # Higher confidence threshold
        iou_threshold=0.5,  # IoU threshold for NMS
        device='cuda'  # Use GPU
    )
    
    # Add multiple zones
    detector.add_zone("Zone 1", (50, 50, 300, 300), ['person'])
    detector.add_zone("Zone 2", (400, 100, 700, 500), ['car', 'truck'])
    
    # Enable alerts for multiple classes
    for class_name in ['person', 'car', 'dog', 'bicycle']:
        detector.enable_alert(class_name, sound=False, log=True)
    
    # Run detection
    detector.run_webcam(camera_id=0)


if __name__ == "__main__":
    print("=" * 60)
    print("📚 Object Detection System - Usage Examples")
    print("=" * 60)
    print("\nThese examples demonstrate different ways to use the system.")
    print("Uncomment the example you want to run.\n")
    
    # Uncomment the example you want to run:
    
    # example_basic_detection()
    # example_with_features()
    # example_get_detections()
    # example_video_processing()
    # example_custom_configuration()
    
    print("\n💡 Tip: Edit this file and uncomment the examples you want to try!")

