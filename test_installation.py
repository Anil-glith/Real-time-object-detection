#!/usr/bin/env python3
"""
Quick test script to verify installation
"""

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        from ultralytics import YOLO
        print("✅ ultralytics imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import ultralytics: {e}")
        return False
    
    try:
        import cv2
        print(f"✅ opencv-python imported successfully (version: {cv2.__version__})")
    except ImportError as e:
        print(f"❌ Failed to import opencv-python: {e}")
        return False
    
    try:
        import numpy as np
        print(f"✅ numpy imported successfully (version: {np.__version__})")
    except ImportError as e:
        print(f"❌ Failed to import numpy: {e}")
        return False
    
    try:
        import torch
        print(f"✅ torch imported successfully (version: {torch.__version__})")
        if torch.cuda.is_available():
            print(f"   🎮 CUDA available: {torch.cuda.get_device_name(0)}")
        else:
            print("   💻 Using CPU")
    except ImportError as e:
        print(f"❌ Failed to import torch: {e}")
        return False
    
    try:
        from src.detector import ObjectDetector
        print("✅ ObjectDetector imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import ObjectDetector: {e}")
        return False
    
    try:
        from src.config import DEFAULT_MODEL
        print(f"✅ Config imported successfully (default model: {DEFAULT_MODEL})")
    except ImportError as e:
        print(f"❌ Failed to import config: {e}")
        return False
    
    return True


def test_model_loading():
    """Test if YOLO model can be loaded"""
    print("\n🧪 Testing model loading...")
    
    try:
        from ultralytics import YOLO
        
        print("📥 Downloading/loading YOLOv8n model (this may take a moment)...")
        model = YOLO('yolov8n.pt')
        print(f"✅ Model loaded successfully!")
        print(f"   Classes: {len(model.names)}")
        print(f"   Sample classes: {list(model.names.values())[:5]}...")
        return True
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("🎯 Object Detection System - Installation Test")
    print("=" * 60)
    print()
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed. Please install dependencies:")
        print("   pip install -r requirements.txt")
        return
    
    # Test model loading
    if not test_model_loading():
        print("\n❌ Model loading failed. Check your internet connection.")
        return
    
    print("\n" + "=" * 60)
    print("✅ All tests passed! Installation is complete.")
    print("=" * 60)
    print("\n🚀 You can now run:")
    print("   python main.py --webcam")
    print("   python main.py --video input.mp4")
    print("   python run_detector.py")


if __name__ == "__main__":
    main()

