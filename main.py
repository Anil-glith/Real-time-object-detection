#!/usr/bin/env python3
"""
Main entry point for Real-Time Object Detection System
"""

import argparse
import sys
from pathlib import Path
from src.detector import ObjectDetector
from src.config import DEFAULT_MODEL, MODEL_OPTIONS, DEFAULT_CONFIDENCE_THRESHOLD


def main():
    """Main function"""
    # Set up logging to handle encoding issues
    import logging
    import sys
    import os

    # Configure logging with safe encoding
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )

    # Handle Unicode encoding for Windows
    if os.name == 'nt':
        try:
            # Try to set console to UTF-8
            os.system('chcp 65001 >nul 2>&1')
        except:
            pass

    parser = argparse.ArgumentParser(
        description="Real-Time Object Detection using YOLOv8",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
 Examples:
   # Run on webcam with default settings
   python main.py --webcam

   # Run on video file
   python main.py --video input.mp4 --output output.mp4

   # Use different model and confidence threshold
   python main.py --webcam --model yolov8m.pt --conf 0.7

   # Enable object counting and alerts
   python main.py --webcam --count --alert person car

   # Add detection zone
   python main.py --webcam --zone "Entrance:100,100,500,400"
        """
    )
    
    # Input sources
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument(
        "--webcam",
        action="store_true",
        help="Use webcam as input source"
    )
    input_group.add_argument(
        "--video",
        type=str,
        help="Path to input video file"
    )
    input_group.add_argument(
        "--image",
        type=str,
        help="Path to input image file"
    )
    input_group.add_argument(
        "--rtsp",
        type=str,
        help="RTSP stream URL"
    )
    
    # Model options
    parser.add_argument(
        "--model",
        type=str,
        default=DEFAULT_MODEL,
        help=f"YOLO model path or name (default: {DEFAULT_MODEL})"
    )
    parser.add_argument(
        "--conf",
        type=float,
        default=DEFAULT_CONFIDENCE_THRESHOLD,
        help=f"Confidence threshold (default: {DEFAULT_CONFIDENCE_THRESHOLD})"
    )
    parser.add_argument(
        "--device",
        type=str,
        choices=["cpu", "cuda", "mps"],
        help="Device to use (auto-detect if not specified)"
    )
    
    # Camera options
    parser.add_argument(
        "--camera-id",
        type=int,
        default=0,
        help="Camera device ID (default: 0)"
    )
    
    # Output options
    parser.add_argument(
        "--output",
        type=str,
        help="Output video file path"
    )
    parser.add_argument(
        "--no-display",
        action="store_true",
        help="Don't display video window (useful for headless servers)"
    )
    
    # Advanced features
    parser.add_argument(
        "--count",
        action="store_true",
        help="Enable object counting"
    )
    parser.add_argument(
        "--alert",
        nargs="+",
        help="Enable alerts for specified classes (e.g., --alert person car)"
    )
    parser.add_argument(
        "--zone",
        nargs="+",
        help="Add detection zone (format: 'Name:x1,y1,x2,y2')"
    )
    parser.add_argument(
        "--save",
        action="store_true",
        help="Enable saving detections (images and logs)"
    )
    parser.add_argument(
        "--save-interval",
        type=int,
        default=1,
        help="Save every Nth frame (default: 1)"
    )
    
    # Display options
    parser.add_argument(
        "--no-fps",
        action="store_true",
        help="Don't show FPS counter"
    )
    parser.add_argument(
        "--no-stats",
        action="store_true",
        help="Don't show detection statistics"
    )
    
    args = parser.parse_args()
    
    # Resolve model path
    model_path = args.model
    if model_path in MODEL_OPTIONS:
        model_path = MODEL_OPTIONS[model_path]
    
    # Initialize detector
    logging.info("=" * 60)
    logging.info("Real-Time Object Detection System")
    logging.info("=" * 60)

    try:
        detector = ObjectDetector(
            model_path=model_path,
            conf_threshold=args.conf,
            device=args.device
        )
    except Exception as e:
        logging.error(f"Error initializing detector: {e}")
        sys.exit(1)
    
    # Enable features
    if args.count:
        detector.enable_object_counting(True)
        logging.info("Object counting enabled")

    if args.alert:
        for class_name in args.alert:
            detector.enable_alert(class_name, sound=True, log=True)
        logging.info(f"Alerts enabled for: {', '.join(args.alert)}")

    if args.zone:
        for zone_str in args.zone:
            try:
                # Parse zone format: "Name:x1,y1,x2,y2"
                parts = zone_str.split(":")
                if len(parts) != 2:
                    raise ValueError("Invalid zone format")
                name = parts[0]
                coords_str = parts[1].split(",")
                if len(coords_str) != 4:
                    raise ValueError("Invalid coordinates")
                coordinates = tuple(map(int, coords_str))
                detector.add_zone(name, coordinates)
            except Exception as e:
                logging.warning(f"Could not parse zone '{zone_str}': {e}")

    if args.save:
        detector.enable_save_detections(True, args.save_interval)
        logging.info(f"Saving detections enabled (interval: {args.save_interval})")
    
    # Run detection based on input source
    try:
        if args.webcam:
            detector.run_webcam(
                camera_id=args.camera_id,
                show_fps=not args.no_fps,
                show_stats=not args.no_stats
            )
        
        elif args.video:
            video_path = Path(args.video)
            if not video_path.exists():
                logging.error(f"Video file not found: {video_path}")
                sys.exit(1)
            detector.run_video(
                video_path=video_path,
                output_path=args.output,
                show_fps=not args.no_fps,
                show_stats=not args.no_stats
            )

        elif args.image:
            image_path = Path(args.image)
            if not image_path.exists():
                logging.error(f"Image file not found: {image_path}")
                sys.exit(1)

            import cv2
            frame = cv2.imread(str(image_path))
            if frame is None:
                logging.error("Could not read image file")
                sys.exit(1)

            annotated_frame = detector.process_frame(frame, draw=True)

            # Save output
            if args.output:
                output_path = Path(args.output)
                cv2.imwrite(str(output_path), annotated_frame)
                logging.info(f"Saved annotated image: {output_path}")

            # Display
            if not args.no_display:
                cv2.imshow("Object Detection", annotated_frame)
                logging.info("Press any key to close...")
                cv2.waitKey(0)
                cv2.destroyAllWindows()
        
        elif args.rtsp:
            import cv2
            logging.info(f"Connecting to RTSP stream: {args.rtsp}")
            # RTSP is handled similar to webcam
            cap = cv2.VideoCapture(args.rtsp)
            if not cap.isOpened():
                logging.error("Could not connect to RTSP stream")
                sys.exit(1)
            cap.release()

            # Use RTSP URL as camera source
            detector.run_webcam(
                camera_id=args.rtsp,  # Pass RTSP URL as camera_id
                show_fps=not args.no_fps,
                show_stats=not args.no_stats
            )

    except KeyboardInterrupt:
        logging.info("Interrupted by user")
    except Exception as e:
        logging.error(f"Error during detection: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

    logging.info("Detection complete!")


if __name__ == "__main__":
    main()

