"""
Real-Time Object Detection System using YOLOv8
Detects multiple objects in live webcam feed with bounding boxes and labels
"""

import cv2
import numpy as np
from ultralytics import YOLO
import time
from collections import defaultdict
import json
from datetime import datetime
import os

class ObjectDetector:
    def __init__(self, model_path='yolov8n.pt', conf_threshold=0.5):
        """
        Initialize the object detector
        
        Args:
            model_path: Path to YOLO model (will auto-download if not found)
            conf_threshold: Confidence threshold for detections
        """
        print("🚀 Loading YOLOv8 model...")
        self.model = YOLO(model_path)
        self.conf_threshold = conf_threshold
        
        # Detection zones (can be customized)
        self.zones = {}
        
        # Object counters
        self.object_counts = defaultdict(int)
        
        # Alert system
        self.alert_objects = set()  # Objects that trigger alerts
        self.alert_sound_enabled = False
        
        # Save detections
        self.save_detections = False
        self.output_dir = "detections"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        
        # Performance metrics
        self.fps_history = []
        
        print("✅ Model loaded successfully!")
    
    def set_detection_zone(self, name, x1, y1, x2, y2):
        """Define a detection zone (rectangular area)"""
        self.zones[name] = {'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2, 'triggered': False}
    
    def enable_alerts(self, object_classes):
        """Enable alerts for specific object classes"""
        self.alert_objects = set(object_classes)
        self.alert_sound_enabled = True
    
    def is_in_zone(self, bbox, zone):
        """Check if bounding box center is in zone"""
        cx = (bbox[0] + bbox[2]) / 2
        cy = (bbox[1] + bbox[3]) / 2
        return (zone['x1'] <= cx <= zone['x2'] and 
                zone['y1'] <= cy <= zone['y2'])
    
    def draw_zones(self, frame):
        """Draw detection zones on frame"""
        for name, zone in self.zones.items():
            color = (0, 0, 255) if zone['triggered'] else (255, 255, 0)
            cv2.rectangle(frame, 
                         (zone['x1'], zone['y1']), 
                         (zone['x2'], zone['y2']), 
                         color, 2)
            cv2.putText(frame, name, 
                       (zone['x1'], zone['y1'] - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    
    def trigger_alert(self, obj_class):
        """Trigger alert for detected object"""
        print(f"⚠️  ALERT: {obj_class} detected!")
        if self.alert_sound_enabled:
            # Simple beep (cross-platform)
            print('\a')  # System beep
    
    def save_detection(self, frame, detections):
        """Save frame with detections"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"{self.output_dir}/detection_{timestamp}.jpg"
        cv2.imwrite(filename, frame)
        
        # Save detection metadata
        meta_file = f"{self.output_dir}/detection_{timestamp}.json"
        with open(meta_file, 'w') as f:
            json.dump(detections, f, indent=2)
    
    def process_frame(self, frame):
        """
        Process a single frame and return annotated frame
        
        Args:
            frame: Input frame from video source
            
        Returns:
            Annotated frame with bounding boxes and labels
        """
        start_time = time.time()
        
        # Run YOLO detection
        results = self.model(frame, conf=self.conf_threshold, verbose=False)[0]
        
        # Reset zone triggers
        for zone in self.zones.values():
            zone['triggered'] = False
        
        # Reset object counters
        self.object_counts.clear()
        
        # Store detection data
        detections = []
        
        # Process each detection
        for box in results.boxes:
            # Extract box coordinates
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            
            # Get confidence and class
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            class_name = results.names[cls]
            
            # Update counter
            self.object_counts[class_name] += 1
            
            # Store detection info
            detections.append({
                'class': class_name,
                'confidence': conf,
                'bbox': [x1, y1, x2, y2]
            })
            
            # Check detection zones
            for zone_name, zone in self.zones.items():
                if self.is_in_zone([x1, y1, x2, y2], zone):
                    zone['triggered'] = True
            
            # Check alerts
            if class_name in self.alert_objects:
                self.trigger_alert(class_name)
            
            # Draw bounding box
            color = (0, 255, 0)  # Green
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            
            # Draw label with background
            label = f"{class_name}: {conf:.2f}"
            (label_width, label_height), baseline = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
            )
            
            # Draw label background
            cv2.rectangle(frame, 
                         (x1, y1 - label_height - 10), 
                         (x1 + label_width, y1), 
                         color, -1)
            
            # Draw label text
            cv2.putText(frame, label, (x1, y1 - 5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
        
        # Draw detection zones
        self.draw_zones(frame)
        
        # Calculate FPS
        fps = 1 / (time.time() - start_time)
        self.fps_history.append(fps)
        if len(self.fps_history) > 30:
            self.fps_history.pop(0)
        avg_fps = sum(self.fps_history) / len(self.fps_history)
        
        # Draw statistics overlay
        self.draw_stats(frame, avg_fps)
        
        # Save detection if enabled
        if self.save_detections and len(detections) > 0:
            self.save_detection(frame, detections)
        
        return frame
    
    def draw_stats(self, frame, fps):
        """Draw statistics overlay on frame"""
        h, w = frame.shape[:2]
        
        # Semi-transparent overlay
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, 10), (300, 120), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)
        
        # FPS
        cv2.putText(frame, f"FPS: {fps:.1f}", (20, 35),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Object counts
        y_offset = 60
        cv2.putText(frame, "Detections:", (20, y_offset),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        y_offset += 25
        for obj_class, count in sorted(self.object_counts.items()):
            text = f"  {obj_class}: {count}"
            cv2.putText(frame, text, (20, y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            y_offset += 20
            if y_offset > h - 20:
                break
    
    def run_webcam(self, camera_id=0):
        """
        Run real-time detection on webcam feed
        
        Args:
            camera_id: Camera device ID (0 for default webcam)
        """
        print(f"📹 Opening camera {camera_id}...")
        cap = cv2.VideoCapture(camera_id)
        
        if not cap.isOpened():
            print("❌ Error: Could not open camera")
            return
        
        # Set camera properties for better performance
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        cap.set(cv2.CAP_PROP_FPS, 30)
        
        print("✅ Camera opened successfully!")
        print("\n🎮 Controls:")
        print("  - Press 'q' to quit")
        print("  - Press 's' to toggle save detections")
        print("  - Press 'z' to set detection zone")
        print("  - Press 'a' to toggle alerts")
        print("\n🚀 Starting detection...\n")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("❌ Error: Could not read frame")
                break
            
            # Process frame
            annotated_frame = self.process_frame(frame)
            
            # Display frame
            cv2.imshow('YOLOv8 Object Detection', annotated_frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                print("\n👋 Shutting down...")
                break
            elif key == ord('s'):
                self.save_detections = not self.save_detections
                status = "enabled" if self.save_detections else "disabled"
                print(f"💾 Save detections: {status}")
            elif key == ord('z'):
                print("🎯 Click and drag to set detection zone")
                # Would implement mouse callback here
            elif key == ord('a'):
                if not self.alert_objects:
                    self.enable_alerts(['person'])
                    print("🔔 Alerts enabled for: person")
                else:
                    self.alert_objects.clear()
                    print("🔕 Alerts disabled")
        
        cap.release()
        cv2.destroyAllWindows()
        print("✅ Cleanup complete!")
    
    def run_video(self, video_path, output_path=None):
        """
        Run detection on a video file
        
        Args:
            video_path: Path to input video
            output_path: Path to save output video (optional)
        """
        print(f"📹 Opening video: {video_path}")
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print("❌ Error: Could not open video")
            return
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Setup video writer if output path provided
        writer = None
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            writer = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        print(f"📊 Video info: {width}x{height} @ {fps}fps, {total_frames} frames")
        print("🚀 Processing video...\n")
        
        frame_count = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # Process frame
            annotated_frame = self.process_frame(frame)
            
            # Write to output video
            if writer:
                writer.write(annotated_frame)
            
            # Display frame
            cv2.imshow('YOLOv8 Object Detection', annotated_frame)
            
            # Progress indicator
            if frame_count % 30 == 0:
                progress = (frame_count / total_frames) * 100
                print(f"Progress: {progress:.1f}% ({frame_count}/{total_frames} frames)")
            
            # Press 'q' to stop
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        if writer:
            writer.release()
        cv2.destroyAllWindows()
        
        print(f"\n✅ Processed {frame_count} frames!")
        if output_path:
            print(f"💾 Output saved to: {output_path}")


def main():
    """Main function to run the detector"""
    
    # Initialize detector
    detector = ObjectDetector(
        model_path='yolov8n.pt',  # Will auto-download if not present
        conf_threshold=0.5
    )
    
    # Example: Set up a detection zone (x1, y1, x2, y2)
    # detector.set_detection_zone("Entrance", 100, 100, 500, 400)
    
    # Example: Enable alerts for specific objects
    # detector.enable_alerts(['person', 'car'])
    
    # Example: Enable saving detections
    # detector.save_detections = True
    
    # Run on webcam
    detector.run_webcam(camera_id=0)
    
    # Or run on video file:
    # detector.run_video('input.mp4', 'output.mp4')


if __name__ == "__main__":
    main()