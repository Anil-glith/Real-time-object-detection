"""
Utility functions for object detection system
"""

import cv2
import numpy as np
from datetime import datetime
from pathlib import Path
import json
import csv
from typing import List, Dict, Tuple, Optional
from src.config import DETECTIONS_LOGS_DIR, DETECTIONS_IMAGES_DIR


def calculate_fps(start_time: float, frame_count: int) -> float:
    """Calculate FPS based on elapsed time and frame count"""
    if frame_count == 0:
        return 0.0
    elapsed = datetime.now().timestamp() - start_time
    return frame_count / elapsed if elapsed > 0 else 0.0


def get_timestamp() -> str:
    """Get formatted timestamp string"""
    return datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]


def draw_bounding_box(
    frame: np.ndarray,
    bbox: List[float],
    label: str,
    confidence: float,
    color: Tuple[int, int, int],
    thickness: int = 2,
    font_scale: float = 0.6,
    font_thickness: int = 2
) -> np.ndarray:
    """
    Draw bounding box with label on frame
    
    Args:
        frame: Input frame (BGR format)
        bbox: Bounding box coordinates [x1, y1, x2, y2]
        label: Class label text
        confidence: Confidence score
        color: Box color (BGR)
        thickness: Box line thickness
        font_scale: Font scale
        font_thickness: Font thickness
    
    Returns:
        Annotated frame
    """
    x1, y1, x2, y2 = map(int, bbox)
    
    # Draw rectangle
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)
    
    # Create label text
    label_text = f"{label}: {confidence:.2f}"
    
    # Get text size
    (text_width, text_height), baseline = cv2.getTextSize(
        label_text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, font_thickness
    )
    
    # Draw label background
    cv2.rectangle(
        frame,
        (x1, y1 - text_height - baseline - 10),
        (x1 + text_width, y1),
        color,
        -1
    )
    
    # Draw label text
    cv2.putText(
        frame,
        label_text,
        (x1, y1 - baseline - 5),
        cv2.FONT_HERSHEY_SIMPLEX,
        font_scale,
        (255, 255, 255),
        font_thickness
    )
    
    return frame


def draw_zone(
    frame: np.ndarray,
    zone_coords: Tuple[int, int, int, int],
    zone_name: str,
    is_triggered: bool = False,
    color: Optional[Tuple[int, int, int]] = None
) -> np.ndarray:
    """
    Draw detection zone on frame
    
    Args:
        frame: Input frame
        zone_coords: Zone coordinates (x1, y1, x2, y2)
        zone_name: Name of the zone
        is_triggered: Whether zone is currently triggered
        color: Optional custom color
    
    Returns:
        Frame with zone drawn
    """
    from src.config import ZONE_DEFAULT_COLOR, ZONE_TRIGGERED_COLOR, ZONE_LINE_THICKNESS
    
    x1, y1, x2, y2 = zone_coords
    
    # Choose color
    if color is None:
        color = ZONE_TRIGGERED_COLOR if is_triggered else ZONE_DEFAULT_COLOR
    
    # Draw zone rectangle
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, ZONE_LINE_THICKNESS)
    
    # Draw zone label
    label_y = y1 - 10 if y1 > 30 else y2 + 25
    cv2.putText(
        frame,
        zone_name,
        (x1, label_y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        color,
        2
    )
    
    return frame


def is_point_in_zone(
    point: Tuple[float, float],
    zone_coords: Tuple[int, int, int, int]
) -> bool:
    """
    Check if a point is inside a zone
    
    Args:
        point: Point coordinates (x, y)
        zone_coords: Zone coordinates (x1, y1, x2, y2)
    
    Returns:
        True if point is in zone
    """
    x, y = point
    x1, y1, x2, y2 = zone_coords
    
    return x1 <= x <= x2 and y1 <= y <= y2


def is_bbox_in_zone(
    bbox: List[float],
    zone_coords: Tuple[int, int, int, int]
) -> bool:
    """
    Check if bounding box center is inside a zone
    
    Args:
        bbox: Bounding box [x1, y1, x2, y2]
        zone_coords: Zone coordinates (x1, y1, x2, y2)
    
    Returns:
        True if bbox center is in zone
    """
    center_x = (bbox[0] + bbox[2]) / 2
    center_y = (bbox[1] + bbox[3]) / 2
    return is_point_in_zone((center_x, center_y), zone_coords)


def save_detection_image(frame: np.ndarray, detections: List[Dict]) -> Optional[str]:
    """
    Save frame with detections as image
    
    Args:
        frame: Annotated frame
        detections: List of detection dictionaries
    
    Returns:
        Path to saved image or None
    """
    from src.config import SAVE_IMAGES, DETECTIONS_IMAGES_DIR
    
    if not SAVE_IMAGES or len(detections) == 0:
        return None
    
    timestamp = get_timestamp()
    filename = f"detection_{timestamp}.jpg"
    filepath = DETECTIONS_IMAGES_DIR / filename
    
    cv2.imwrite(str(filepath), frame)
    return str(filepath)


def save_detection_log(
    detections: List[Dict],
    frame_number: int,
    fps: float,
    source: str = "webcam"
) -> Optional[str]:
    """
    Save detection log as JSON
    
    Args:
        detections: List of detection dictionaries
        frame_number: Current frame number
        fps: Current FPS
        source: Video source identifier
    
    Returns:
        Path to saved log file or None
    """
    from src.config import SAVE_LOGS, DETECTIONS_LOGS_DIR
    
    if not SAVE_LOGS:
        return None
    
    timestamp = get_timestamp()
    log_data = {
        "timestamp": timestamp,
        "frame_number": frame_number,
        "fps": fps,
        "source": source,
        "total_detections": len(detections),
        "detections": detections
    }
    
    filename = f"detection_{timestamp}.json"
    filepath = DETECTIONS_LOGS_DIR / filename
    
    with open(filepath, 'w') as f:
        json.dump(log_data, f, indent=2)
    
    return str(filepath)


def save_detection_csv(
    detections: List[Dict],
    frame_number: int,
    fps: float,
    source: str = "webcam"
) -> Optional[str]:
    """
    Save detection log as CSV
    
    Args:
        detections: List of detection dictionaries
        frame_number: Current frame number
        fps: Current FPS
        source: Video source identifier
    
    Returns:
        Path to saved CSV file or None
    """
    from src.config import SAVE_LOGS, DETECTIONS_LOGS_DIR
    
    if not SAVE_LOGS:
        return None
    
    timestamp = get_timestamp()
    filename = f"detections_{datetime.now().strftime('%Y%m%d')}.csv"
    filepath = DETECTIONS_LOGS_DIR / filename
    
    # Check if file exists to determine if we need headers
    file_exists = filepath.exists()
    
    with open(filepath, 'a', newline='') as f:
        writer = csv.writer(f)
        
        # Write header if new file
        if not file_exists:
            writer.writerow([
                "timestamp", "frame_number", "fps", "source",
                "class", "confidence", "x1", "y1", "x2", "y2"
            ])
        
        # Write detection rows
        for det in detections:
            writer.writerow([
                timestamp, frame_number, fps, source,
                det.get("class", ""), det.get("confidence", 0.0),
                det.get("bbox", [0, 0, 0, 0])[0],
                det.get("bbox", [0, 0, 0, 0])[1],
                det.get("bbox", [0, 0, 0, 0])[2],
                det.get("bbox", [0, 0, 0, 0])[3]
            ])
    
    return str(filepath)


def count_objects(detections: List[Dict]) -> Dict[str, int]:
    """
    Count objects by class from detections
    
    Args:
        detections: List of detection dictionaries
    
    Returns:
        Dictionary mapping class names to counts
    """
    counts = {}
    for det in detections:
        class_name = det.get("class", "unknown")
        counts[class_name] = counts.get(class_name, 0) + 1
    return counts


def draw_statistics(
    frame: np.ndarray,
    fps: float,
    object_counts: Dict[str, int],
    total_detections: int
) -> np.ndarray:
    """
    Draw statistics overlay on frame
    
    Args:
        frame: Input frame
        fps: Current FPS
        object_counts: Dictionary of object counts by class
        total_detections: Total number of detections
    
    Returns:
        Frame with statistics drawn
    """
    from src.config import COLORS
    
    # Background panel
    panel_height = 30 + len(object_counts) * 25
    cv2.rectangle(
        frame,
        (10, 10),
        (300, panel_height),
        (0, 0, 0),
        -1
    )
    cv2.rectangle(
        frame,
        (10, 10),
        (300, panel_height),
        COLORS["default"],
        2
    )
    
    # FPS
    y_offset = 30
    cv2.putText(
        frame,
        f"FPS: {fps:.1f}",
        (20, y_offset),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        COLORS["text"],
        2
    )
    
    # Total detections
    y_offset += 25
    cv2.putText(
        frame,
        f"Total Objects: {total_detections}",
        (20, y_offset),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        COLORS["text"],
        2
    )
    
    # Object counts
    y_offset += 25
    for class_name, count in sorted(object_counts.items()):
        cv2.putText(
            frame,
            f"  {class_name}: {count}",
            (20, y_offset),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            COLORS["text"],
            1
        )
        y_offset += 20
    
    return frame


def play_alert_sound():
    """Play system alert sound"""
    try:
        import winsound
        winsound.Beep(1000, 200)  # Windows
    except:
        try:
            import os
            os.system("afplay /System/Library/Sounds/Glass.aiff")  # macOS
        except:
            try:
                import os
                os.system("aplay /usr/share/sounds/alsa/Front_Left.wav")  # Linux
            except:
                pass  # No sound available


def get_device() -> str:
    """
    Automatically detect and return best available device
    
    Returns:
        Device string ('cpu', 'cuda', or 'mps')
    """
    import torch
    
    if torch.cuda.is_available():
        return "cuda"
    elif hasattr(torch.backends, 'mps') and torch.backends.mps.is_available():
        return "mps"
    else:
        return "cpu"

