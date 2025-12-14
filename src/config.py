"""
Configuration settings for the object detection system
"""

import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).parent.parent
MODELS_DIR = BASE_DIR / "models"
DETECTIONS_DIR = BASE_DIR / "detections"
DETECTIONS_IMAGES_DIR = DETECTIONS_DIR / "images"
DETECTIONS_VIDEOS_DIR = DETECTIONS_DIR / "videos"
DETECTIONS_LOGS_DIR = DETECTIONS_DIR / "logs"
CONFIG_DIR = BASE_DIR / "config"

# Create directories if they don't exist
for directory in [MODELS_DIR, DETECTIONS_DIR, DETECTIONS_IMAGES_DIR, 
                  DETECTIONS_VIDEOS_DIR, DETECTIONS_LOGS_DIR, CONFIG_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Model configuration
DEFAULT_MODEL = "yolov8n.pt"
MODEL_OPTIONS = {
    "nano": "yolov8n.pt",
    "small": "yolov8s.pt",
    "medium": "yolov8m.pt",
    "large": "yolov8l.pt",
    "xlarge": "yolov8x.pt"
}

# Detection settings
DEFAULT_CONFIDENCE_THRESHOLD = 0.5
DEFAULT_IOU_THRESHOLD = 0.45
DEFAULT_DEVICE = "cpu"  # "cpu" or "cuda" or "mps" (for Apple Silicon)

# Video settings
DEFAULT_FPS = 30
DEFAULT_FRAME_WIDTH = 640
DEFAULT_FRAME_HEIGHT = 480
DEFAULT_VIDEO_CODEC = "mp4v"

# Visualization settings
BOX_THICKNESS = 2
FONT_SCALE = 0.6
FONT_THICKNESS = 2
LABEL_PADDING = 5

# Color scheme (BGR format for OpenCV)
COLORS = {
    "default": (0, 255, 0),      # Green
    "alert": (0, 0, 255),        # Red
    "zone": (0, 255, 255),       # Yellow
    "text": (255, 255, 255),     # White
    "background": (0, 0, 0),     # Black
}

# Class-specific colors (for 80 COCO classes)
CLASS_COLORS = [
    (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255),
    (0, 255, 255), (128, 0, 0), (0, 128, 0), (0, 0, 128), (128, 128, 0),
    (128, 0, 128), (0, 128, 128), (192, 192, 192), (128, 128, 128), (153, 153, 255),
    (153, 51, 102), (255, 255, 204), (204, 255, 255), (102, 0, 102), (255, 128, 128),
    (0, 102, 204), (204, 204, 255), (0, 0, 128), (255, 0, 127), (102, 0, 0),
    (204, 0, 204), (0, 255, 127), (127, 0, 255), (127, 255, 0), (204, 204, 0),
    (51, 153, 255), (102, 255, 102), (255, 153, 51), (153, 255, 153), (255, 102, 102),
    (102, 102, 255), (255, 204, 102), (204, 102, 255), (102, 255, 204), (255, 51, 153),
    (153, 51, 255), (51, 255, 153), (255, 153, 204), (204, 255, 102), (102, 153, 255),
    (255, 102, 204), (153, 204, 255), (204, 153, 255), (102, 204, 255), (255, 204, 153),
    (153, 255, 204), (204, 102, 153), (102, 255, 153), (255, 153, 102), (153, 102, 255),
    (255, 204, 204), (204, 255, 204), (102, 255, 204), (255, 102, 153), (153, 255, 102),
    (204, 153, 204), (102, 204, 204), (255, 153, 153), (153, 204, 153), (204, 255, 153),
    (102, 153, 204), (255, 204, 102), (153, 102, 204), (204, 204, 102), (102, 255, 102),
    (255, 153, 204), (153, 255, 51), (204, 102, 102), (102, 153, 153), (255, 204, 51),
    (153, 51, 153), (204, 204, 51), (102, 102, 153), (255, 51, 102), (153, 204, 51),
]

# Alert settings
ALERT_SOUND_ENABLED = False
ALERT_EMAIL_ENABLED = False
ALERT_LOG_ENABLED = True

# Save settings
SAVE_IMAGES = True
SAVE_VIDEOS = True
SAVE_LOGS = True
SAVE_INTERVAL = 1  # Save every N frames (1 = every frame)

# Performance settings
TARGET_FPS = 30
FRAME_SKIP = 0  # Process every Nth frame (0 = process all frames)
MAX_QUEUE_SIZE = 10

# Zone settings
ZONE_DEFAULT_COLOR = COLORS["zone"]
ZONE_TRIGGERED_COLOR = COLORS["alert"]
ZONE_LINE_THICKNESS = 2

