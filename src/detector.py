"""
Main object detection engine using YOLOv8
"""

import cv2
import numpy as np
from typing import List, Dict, Optional, Tuple, Union
from pathlib import Path
from datetime import datetime
import time

from ultralytics import YOLO
from src.config import (
    DEFAULT_MODEL, DEFAULT_CONFIDENCE_THRESHOLD, DEFAULT_IOU_THRESHOLD,
    DEFAULT_DEVICE, CLASS_COLORS, COLORS, BOX_THICKNESS, FONT_SCALE, FONT_THICKNESS
)
from src.utils import (
    draw_bounding_box, draw_zone, is_bbox_in_zone, save_detection_image,
    save_detection_log, save_detection_csv, count_objects, draw_statistics,
    calculate_fps, get_timestamp, play_alert_sound, get_device
)


class ObjectDetector:
    """
    Real-time object detection using YOLOv8
    """
    
    def __init__(
        self,
        model_path: str = DEFAULT_MODEL,
        conf_threshold: float = DEFAULT_CONFIDENCE_THRESHOLD,
        iou_threshold: float = DEFAULT_IOU_THRESHOLD,
        device: Optional[str] = None
    ):
        """
        Initialize object detector
        
        Args:
            model_path: Path to YOLO model file
            conf_threshold: Confidence threshold (0.0-1.0)
            iou_threshold: IoU threshold for NMS
            device: Device to use ('cpu', 'cuda', 'mps', or None for auto-detect)
        """
        import logging
        logging.info(f"Loading YOLO model: {model_path}")

        # Load model
        self.model = YOLO(model_path)

        # Set device
        if device is None:
            device = get_device()
        self.device = device
        logging.info(f"Using device: {device}")

        # Set thresholds
        self.conf_threshold = conf_threshold
        self.iou_threshold = iou_threshold

        # Get class names
        self.class_names = self.model.names
        logging.info(f"Model loaded! Detecting {len(self.class_names)} classes")
        
        # Advanced features
        self.object_counting_enabled = False
        self.zones = []  # List of detection zones
        self.alerts = {}  # Alert configuration
        self.save_enabled = False
        self.save_interval = 1
        self.frame_count = 0
        
        # Statistics
        self.total_detections = 0
        self.start_time = time.time()
    
    def process_frame(
        self,
        frame: np.ndarray,
        draw: bool = True,
        return_detections: bool = False
    ) -> Union[np.ndarray, Tuple[np.ndarray, List[Dict]], List[Dict]]:
        """
        Process a single frame and return annotated frame and/or detections
        
        Args:
            frame: Input frame (BGR format)
            draw: Whether to draw bounding boxes on frame
            return_detections: Whether to return detection list
        
        Returns:
            Annotated frame, or (frame, detections), or just detections
        """
        # Run inference
        results = self.model(
            frame,
            conf=self.conf_threshold,
            iou=self.iou_threshold,
            device=self.device,
            verbose=False
        )[0]
        
        # Parse detections
        detections = []
        annotated_frame = frame.copy() if draw else None
        
        # Process each detection
        for box in results.boxes:
            # Get coordinates
            x1, y1, x2, y2 = map(float, box.xyxy[0].cpu().numpy())
            confidence = float(box.conf[0].cpu().numpy())
            class_id = int(box.cls[0].cpu().numpy())
            class_name = self.class_names[class_id]
            
            # Create detection dictionary
            detection = {
                "bbox": [x1, y1, x2, y2],
                "confidence": confidence,
                "class": class_name,
                "class_id": class_id
            }
            detections.append(detection)
            
            # Draw bounding box if enabled
            if draw and annotated_frame is not None:
                # Get color for this class
                color = CLASS_COLORS[class_id % len(CLASS_COLORS)]
                
                # Check if in any zone
                in_zone = False
                for zone in self.zones:
                    if zone.get("active", True) and is_bbox_in_zone(
                        detection["bbox"],
                        zone["coordinates"]
                    ):
                        # Check if this class triggers the zone
                        trigger_classes = zone.get("trigger_classes", [])
                        if not trigger_classes or class_name in trigger_classes:
                            in_zone = True
                            zone["triggered"] = True
                            zone["last_trigger_time"] = datetime.now()
                            break
                
                # Use alert color if in triggered zone
                box_color = COLORS["alert"] if in_zone else color
                
                # Draw bounding box
                annotated_frame = draw_bounding_box(
                    annotated_frame,
                    detection["bbox"],
                    class_name,
                    confidence,
                    box_color,
                    BOX_THICKNESS,
                    FONT_SCALE,
                    FONT_THICKNESS
                )
        
        # Draw zones
        if draw and annotated_frame is not None:
            for zone in self.zones:
                if zone.get("active", True):
                    is_triggered = zone.get("triggered", False)
                    annotated_frame = draw_zone(
                        annotated_frame,
                        zone["coordinates"],
                        zone.get("name", "Zone"),
                        is_triggered
                    )
                    # Reset triggered flag for next frame
                    zone["triggered"] = False
        
        # Check alerts
        self._check_alerts(detections)
        
        # Update statistics
        self.total_detections += len(detections)
        self.frame_count += 1
        
        # Save detections if enabled
        if self.save_enabled and self.frame_count % self.save_interval == 0:
            if annotated_frame is not None:
                save_detection_image(annotated_frame, detections)
            save_detection_log(detections, self.frame_count, 0.0, "webcam")
            save_detection_csv(detections, self.frame_count, 0.0, "webcam")
        
        # Return based on parameters
        if return_detections:
            if draw:
                return annotated_frame, detections
            else:
                return detections
        else:
            return annotated_frame if draw else frame
    
    def _check_alerts(self, detections: List[Dict]):
        """Check if any detections trigger alerts"""
        for detection in detections:
            class_name = detection["class"]
            if class_name in self.alerts:
                alert_config = self.alerts[class_name]
                if alert_config.get("enabled", False):
                    # Play sound
                    if alert_config.get("sound", False):
                        play_alert_sound()
                    
                    # Log alert
                    if alert_config.get("log", False):
                        import logging
                        logging.warning(f"ALERT: {class_name} detected (confidence: {detection['confidence']:.2f})")
    
    def enable_object_counting(self, enabled: bool = True):
        """Enable/disable object counting"""
        self.object_counting_enabled = enabled
    
    def add_zone(
        self,
        name: str,
        coordinates: Tuple[int, int, int, int],
        trigger_classes: Optional[List[str]] = None,
        active: bool = True
    ):
        """
        Add a detection zone
        
        Args:
            name: Zone name
            coordinates: Zone coordinates (x1, y1, x2, y2)
            trigger_classes: List of class names that trigger the zone (None = all classes)
            active: Whether zone is active
        """
        zone = {
            "name": name,
            "coordinates": coordinates,
            "trigger_classes": trigger_classes or [],
            "active": active,
            "triggered": False,
            "last_trigger_time": None
        }
        self.zones.append(zone)
        import logging
        logging.info(f"Added zone: {name} at {coordinates}")
    
    def remove_zone(self, name: str):
        """Remove a detection zone by name"""
        self.zones = [z for z in self.zones if z["name"] != name]
        import logging
        logging.info(f"Removed zone: {name}")
    
    def enable_alert(
        self,
        class_name: str,
        sound: bool = True,
        log: bool = True,
        email: bool = False
    ):
        """
        Enable alerts for a specific class
        
        Args:
            class_name: Class name to monitor
            sound: Play sound alert
            log: Log alert to console
            email: Send email alert (not implemented)
        """
        self.alerts[class_name] = {
            "enabled": True,
            "sound": sound,
            "log": log,
            "email": email
        }
        import logging
        logging.info(f"Enabled alerts for: {class_name}")
    
    def disable_alert(self, class_name: str):
        """Disable alerts for a specific class"""
        if class_name in self.alerts:
            self.alerts[class_name]["enabled"] = False
            import logging
            logging.info(f"Disabled alerts for: {class_name}")
    
    def enable_save_detections(
        self,
        enabled: bool = True,
        interval: int = 1
    ):
        """
        Enable saving detections
        
        Args:
            enabled: Enable/disable saving
            interval: Save every Nth frame
        """
        self.save_enabled = enabled
        self.save_interval = interval
        import logging
        logging.info(f"Save detections: {'enabled' if enabled else 'disabled'} (interval: {interval})")
    
    def run_webcam(
        self,
        camera_id: Union[int, str] = 0,
        show_fps: bool = True,
        show_stats: bool = True
    ):
        """
        Run detection on webcam feed

        Args:
            camera_id: Camera device ID (int) or RTSP URL (str)
            show_fps: Show FPS counter
            show_stats: Show detection statistics
        """
        import logging
        if isinstance(camera_id, str):
            logging.info(f"Starting RTSP stream detection: {camera_id}")
        else:
            logging.info(f"Starting webcam detection (camera {camera_id})...")
        logging.info("Press 'q' to quit, 's' to save snapshot, 'p' to pause")
        
        cap = cv2.VideoCapture(camera_id)

        if not cap.isOpened():
            import logging
            logging.error(f"Could not open camera/stream {camera_id}")
            return
        
        # Set camera properties (only for local cameras)
        if isinstance(camera_id, int):
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            cap.set(cv2.CAP_PROP_FPS, 30)
        
        fps_start_time = time.time()
        fps_frame_count = 0
        current_fps = 0.0
        paused = False
        
        try:
            while True:
                if not paused:
                    ret, frame = cap.read()
                    if not ret:
                        import logging
                        logging.error("Could not read frame")
                        break
                    
                    # Process frame
                    annotated_frame = self.process_frame(frame, draw=True)
                    
                    # Calculate FPS
                    fps_frame_count += 1
                    if fps_frame_count % 30 == 0:
                        current_fps = calculate_fps(fps_start_time, fps_frame_count)
                        fps_start_time = time.time()
                        fps_frame_count = 0
                    
                    # Draw statistics
                    if show_stats:
                        object_counts = count_objects(
                            self.process_frame(frame, draw=False, return_detections=True)
                        )
                        total = sum(object_counts.values())
                        annotated_frame = draw_statistics(
                            annotated_frame,
                            current_fps,
                            object_counts,
                            total
                        )
                    elif show_fps:
                        cv2.putText(
                            annotated_frame,
                            f"FPS: {current_fps:.1f}",
                            (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.7,
                            COLORS["text"],
                            2
                        )
                    
                    # Display frame
                    cv2.imshow("Object Detection", annotated_frame)
                
                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    # Save snapshot
                    timestamp = get_timestamp()
                    filename = f"snapshot_{timestamp}.jpg"
                    cv2.imwrite(filename, annotated_frame if not paused else frame)
                    import logging
                    logging.info(f"Saved snapshot: {filename}")
                elif key == ord('p'):
                    paused = not paused
                    import logging
                    logging.info(f"{'Paused' if paused else 'Resumed'}")
        
        except KeyboardInterrupt:
            import logging
            logging.info("Interrupted by user")

        finally:
            cap.release()
            cv2.destroyAllWindows()
            import logging
            logging.info("Detection stopped")
    
    def run_video(
        self,
        video_path: Union[str, Path],
        output_path: Optional[Union[str, Path]] = None,
        show_fps: bool = True,
        show_stats: bool = True
    ):
        """
        Run detection on video file
        
        Args:
            video_path: Path to input video file
            output_path: Path to save annotated video (None = don't save)
            show_fps: Show FPS counter
            show_stats: Show detection statistics
        """
        video_path = Path(video_path)
        if not video_path.exists():
            import logging
            logging.error(f"Video file not found: {video_path}")
            return

        import logging
        logging.info(f"Processing video: {video_path}")

        cap = cv2.VideoCapture(str(video_path))

        if not cap.isOpened():
            import logging
            logging.error("Could not open video file")
            return
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        import logging
        logging.info(f"Video info: {width}x{height} @ {fps} FPS, {total_frames} frames")

        # Setup video writer if output specified
        writer = None
        if output_path:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            writer = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))
            logging.info(f"Saving output to: {output_path}")
        
        fps_start_time = time.time()
        fps_frame_count = 0
        current_fps = 0.0
        frame_number = 0
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame_number += 1
                
                # Process frame
                annotated_frame = self.process_frame(frame, draw=True)
                
                # Calculate FPS
                fps_frame_count += 1
                if fps_frame_count % 30 == 0:
                    current_fps = calculate_fps(fps_start_time, fps_frame_count)
                    fps_start_time = time.time()
                    fps_frame_count = 0
                
                # Draw statistics
                if show_stats:
                    detections = self.process_frame(frame, draw=False, return_detections=True)
                    object_counts = count_objects(detections)
                    total = sum(object_counts.values())
                    annotated_frame = draw_statistics(
                        annotated_frame,
                        current_fps,
                        object_counts,
                        total
                    )
                elif show_fps:
                    cv2.putText(
                        annotated_frame,
                        f"FPS: {current_fps:.1f} | Frame: {frame_number}/{total_frames}",
                        (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        COLORS["text"],
                        2
                    )
                
                # Write frame if output specified
                if writer:
                    writer.write(annotated_frame)
                
                # Display frame
                cv2.imshow("Object Detection", annotated_frame)
                
                # Progress update
                if frame_number % 30 == 0:
                    progress = (frame_number / total_frames) * 100
                    import logging
                    logging.info(f"Progress: {progress:.1f}% ({frame_number}/{total_frames})")

                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break

        except KeyboardInterrupt:
            import logging
            logging.info("Interrupted by user")

        finally:
            cap.release()
            if writer:
                writer.release()
            cv2.destroyAllWindows()
            import logging
            logging.info(f"Video processing complete! Processed {frame_number} frames")

