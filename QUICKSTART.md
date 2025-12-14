# 🚀 Quick Start Guide

Get up and running with the Object Detection System in 5 minutes!

## Step 1: Install Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

## Step 2: Test Installation

```bash
python test_installation.py
```

This will:
- ✅ Check all required packages are installed
- ✅ Download YOLOv8n model (if not already present)
- ✅ Verify everything works

## Step 3: Run Detection

### Option A: Simple Webcam Detection
```bash
python main.py --webcam
```

### Option B: Interactive Menu
```bash
python run_detector.py
```

### Option C: Process Video File
```bash
python main.py --video input.mp4 --output output.mp4
```

## Step 4: Try Advanced Features

```bash
# With object counting
python main.py --webcam --count

# With alerts
python main.py --webcam --alert person car

# With detection zone
python main.py --webcam --zone "Entrance:100,100,500,400"

# Save detections
python main.py --webcam --save
```

## Keyboard Controls

When detection is running:
- **'q'** - Quit
- **'s'** - Save snapshot
- **'p'** - Pause/Resume

## Common Issues

### Camera not working?
```bash
# Try different camera ID
python main.py --webcam --camera-id 1
```

### Low FPS?
```bash
# Use smaller model
python main.py --webcam --model yolov8n.pt

# Lower confidence threshold
python main.py --webcam --conf 0.3
```

### Out of memory?
```bash
# Use nano model
python main.py --webcam --model yolov8n.pt
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [example_usage.py](example_usage.py) for programmatic examples
- Customize settings in `src/config.py`

## Need Help?

1. Check the troubleshooting section in README.md
2. Run `python test_installation.py` to diagnose issues
3. Make sure all dependencies are installed correctly

---

**Happy detecting! 🎯**

