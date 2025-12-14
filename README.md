# 🎯 Real-Time Object Detection Using YOLO

A production-ready real-time object detection system that detects and tracks multiple objects in live video feeds using YOLOv8. The system processes webcam feeds at 20-60 FPS, draws bounding boxes around detected objects, displays class names with confidence scores, and provides advanced features like detection zones, alerts, and save functionality.

## ✨ Features

### Core Features
- ✅ **Detects 80+ common objects** (person, car, dog, cat, bicycle, etc.)
- ✅ **Real-time processing** at 20-60 FPS
- ✅ **Accurate bounding boxes** with class labels and confidence scores
- ✅ **Multiple input sources**: Webcam, video files, IP cameras (RTSP), images
- ✅ **GPU acceleration** support (CUDA, MPS)
- ✅ **Multiple YOLO models**: nano, small, medium, large, xlarge

### Advanced Features
- 📊 **Object counting** - Count objects by class in real-time
- 🚨 **Detection zones** - Define areas and trigger alerts when objects enter
- ⚠️ **Alarm system** - Sound and log alerts for specific objects
- 💾 **Save detections** - Export images, videos, and logs (JSON/CSV)
- 🎨 **Color-coded visualization** - Different colors for different object classes
- 📈 **Real-time statistics** - FPS counter and detection statistics overlay

## 🚀 Quick Start

### Installation

1. **Clone or download this repository**
   ```bash
   cd "Object dictetor"
   ```

2. **Create virtual environment (recommended)**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python -c "from ultralytics import YOLO; print('✅ Installation successful!')"
   ```

### Basic Usage

**Run on webcam:**
```bash
python main.py --webcam
```

**Run on video file:**
```bash
python main.py --video input.mp4 --output output.mp4
```

**Use different model:**
```bash
python main.py --webcam --model yolov8m.pt --conf 0.7
```

**Enable object counting:**
```bash
python main.py --webcam --count
```

**Enable alerts for specific objects:**
```bash
python main.py --webcam --alert person car
```

**Add detection zone:**
```bash
python main.py --webcam --zone "Entrance:100,100,500,400"
```

**Save detections:**
```bash
python main.py --webcam --save --save-interval 5
```

## 📖 Usage Examples

### Example 1: Basic Webcam Detection
```bash
python main.py --webcam
```
- Detects objects in real-time from your webcam
- Press 'q' to quit
- Press 's' to save a snapshot
- Press 'p' to pause/resume

### Example 2: Process Video File
```bash
python main.py --video input.mp4 --output annotated_output.mp4
```
- Processes video file frame by frame
- Saves annotated video to output file
- Shows progress in console

### Example 3: Advanced Detection with All Features
```bash
python main.py --webcam \
    --model yolov8m.pt \
    --conf 0.6 \
    --count \
    --alert person car \
    --zone "Restricted:50,50,300,300" \
    --save \
    --save-interval 10
```

### Example 4: Process Image
```bash
python main.py --image photo.jpg --output detected_photo.jpg
```

### Example 5: RTSP Stream
```bash
python main.py --rtsp rtsp://username:password@ip_address:port/stream
```

## 🎮 Keyboard Controls

When running detection:
- **'q'** - Quit application
- **'s'** - Save snapshot of current frame
- **'p'** - Pause/resume detection

## 📁 Project Structure

```
object-detection/
│
├── main.py                 # Main entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── .gitignore            # Git ignore file
│
├── src/                   # Source code
│   ├── __init__.py
│   ├── detector.py        # Main detection engine
│   ├── config.py          # Configuration settings
│   └── utils.py           # Helper functions
│
├── models/                # YOLO models (auto-downloaded)
│   └── yolov8n.pt
│
└── detections/            # Output directory
    ├── images/            # Saved detection images
    ├── videos/            # Annotated videos
    └── logs/              # Detection logs (JSON/CSV)
```

## ⚙️ Configuration

Edit `src/config.py` to customize:
- Default model and confidence threshold
- Colors and visualization settings
- Save settings and intervals
- Zone and alert configurations

## 🔧 Command Line Arguments

```
Required (choose one):
  --webcam              Use webcam as input
  --video PATH          Process video file
  --image PATH          Process image file
  --rtsp URL            Use RTSP stream

Model Options:
  --model MODEL         YOLO model (yolov8n.pt, yolov8s.pt, etc.)
  --conf FLOAT          Confidence threshold (0.0-1.0)
  --device DEVICE       Device (cpu, cuda, mps)

Camera Options:
  --camera-id INT       Camera device ID (default: 0)

Output Options:
  --output PATH         Output file path
  --no-display          Don't show video window

Advanced Features:
  --count               Enable object counting
  --alert CLASSES       Enable alerts for classes
  --zone ZONES          Add detection zones
  --save                Enable saving detections
  --save-interval INT   Save every Nth frame

Display Options:
  --no-fps              Hide FPS counter
  --no-stats            Hide statistics overlay
```

## 🎯 Model Options

| Model | Size | Speed (GPU) | Accuracy (mAP) | Use Case |
|-------|------|-------------|----------------|----------|
| yolov8n.pt | 6.2 MB | 80+ FPS | 37.3 | Fastest, lowest accuracy |
| yolov8s.pt | 21.5 MB | 50+ FPS | 44.9 | Balanced |
| yolov8m.pt | 49.7 MB | 30+ FPS | 50.2 | Better accuracy |
| yolov8l.pt | 83.7 MB | 20+ FPS | 52.9 | High accuracy |
| yolov8x.pt | 130.5 MB | 15+ FPS | 53.9 | Highest accuracy |

## 📊 Performance

### Expected FPS (on RTX 3060 GPU)
- **yolov8n**: 100+ FPS
- **yolov8s**: 60+ FPS
- **yolov8m**: 40+ FPS
- **yolov8l**: 25+ FPS
- **yolov8x**: 20+ FPS

### Expected FPS (on CPU - Intel i7)
- **yolov8n**: 20-30 FPS
- **yolov8s**: 10-15 FPS
- **yolov8m**: 5-10 FPS

## 🐛 Troubleshooting

### Camera not working
- Check camera permissions
- Try different camera IDs: `--camera-id 1` or `--camera-id 2`
- Verify camera is not being used by another application

### Low FPS
- Use smaller model: `--model yolov8n.pt`
- Lower input resolution (edit code)
- Use GPU: `--device cuda` (if available)
- Reduce confidence threshold: `--conf 0.3`

### Out of memory
- Use smaller model
- Process smaller video files
- Reduce batch size

### Model download fails
- Check internet connection
- Models are downloaded automatically on first use
- Manual download: Visit https://github.com/ultralytics/ultralytics

## 🔮 Advanced Usage

### Programmatic API

```python
from src.detector import ObjectDetector
import cv2

# Initialize detector
detector = ObjectDetector(
    model_path='yolov8n.pt',
    conf_threshold=0.5,
    device='cuda'  # or 'cpu'
)

# Enable features
detector.enable_object_counting(True)
detector.enable_alert('person', sound=True, log=True)
detector.add_zone('Entrance', (100, 100, 500, 400))
detector.enable_save_detections(True, interval=10)

# Process frame
cap = cv2.VideoCapture(0)
ret, frame = cap.read()
annotated_frame = detector.process_frame(frame)

# Or get detections
annotated_frame, detections = detector.process_frame(
    frame, 
    draw=True, 
    return_detections=True
)

# Run webcam
detector.run_webcam(camera_id=0)
```

## 📝 Detection Output Format

### JSON Log Format
```json
{
  "timestamp": "20241211_143022_123",
  "frame_number": 1234,
  "fps": 45.2,
  "source": "webcam",
  "total_detections": 3,
  "detections": [
    {
      "bbox": [120, 80, 250, 400],
      "confidence": 0.94,
      "class": "person",
      "class_id": 0
    },
    {
      "bbox": [500, 200, 750, 450],
      "confidence": 0.91,
      "class": "car",
      "class_id": 2
    }
  ]
}
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [Ultralytics](https://ultralytics.com/) for YOLOv8
- [OpenCV](https://opencv.org/) for computer vision
- [PyTorch](https://pytorch.org/) for deep learning

## 📚 Resources

- [YOLOv8 Documentation](https://docs.ultralytics.com/)
- [OpenCV Python Tutorials](https://docs.opencv.org/)
- [COCO Dataset](https://cocodataset.org/)

## 💬 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the documentation
3. Open an issue on GitHub

---

**Made with ❤️ for real-time object detection**

