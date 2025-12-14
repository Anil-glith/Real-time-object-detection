import React, { useRef, useEffect } from 'react';
import Webcam from 'react-webcam';
import { useWebcam } from '../../hooks/useWebcam';
import { useWebSocket } from '../../hooks/useWebSocket';
import { drawDetectionsOnVideo } from '../../utils/canvas.utils';
import { Detection } from '../../types';
import { Camera, Square, RotateCcw } from 'lucide-react';
import { Button } from '../common/Button';

interface WebcamDetectionProps {
  onDetection?: (detections: Detection[]) => void;
}

export const WebcamDetection: React.FC<WebcamDetectionProps> = ({ onDetection }) => {
  const { webcamRef, isActive, start, stop, capture, switchCamera } = useWebcam();
  const { detections, fps, isConnected } = useWebSocket('/ws/detect/stream');
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const videoRef = useRef<HTMLVideoElement>(null);

  useEffect(() => {
    if (onDetection) {
      onDetection(detections);
    }
  }, [detections, onDetection]);

  useEffect(() => {
    if (!isActive || !webcamRef.current || !canvasRef.current) return;

    const interval = setInterval(() => {
      const video = webcamRef.current?.video;
      if (video && canvasRef.current) {
        drawDetectionsOnVideo(canvasRef.current, video, detections);
      }
    }, 100); // 10 FPS

    return () => clearInterval(interval);
  }, [isActive, detections, webcamRef]);

  const handleStart = () => {
    start();
    // Connect WebSocket when starting
    if (!isConnected) {
      // WebSocket connection is handled by useWebSocket hook
    }
  };

  const handleStop = () => {
    stop();
  };

  const handleCapture = () => {
    const screenshot = capture();
    if (screenshot) {
      const link = document.createElement('a');
      link.download = `detection_${Date.now()}.jpg`;
      link.href = screenshot;
      link.click();
    }
  };

  return (
    <div className="relative w-full">
      <div className="relative bg-black rounded-lg overflow-hidden">
        {isActive ? (
          <>
            <Webcam
              ref={webcamRef}
              audio={false}
              screenshotFormat="image/jpeg"
              className="w-full"
              videoConstraints={{
                facingMode: 'user',
              }}
            />
            <canvas
              ref={canvasRef}
              className="absolute top-0 left-0 w-full h-full pointer-events-none"
            />
            <div className="absolute top-4 left-4 bg-black/50 text-white px-3 py-1 rounded flex items-center gap-2">
              <span>FPS: {fps.toFixed(1)}</span>
              {isConnected && (
                <span className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></span>
              )}
            </div>
            <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 flex gap-2">
              <Button variant="error" size="sm" onClick={handleStop}>
                <Square className="w-4 h-4 mr-2" />
                Stop
              </Button>
              <Button variant="secondary" size="sm" onClick={handleCapture}>
                <Camera className="w-4 h-4 mr-2" />
                Capture
              </Button>
              <Button variant="outline" size="sm" onClick={switchCamera}>
                <RotateCcw className="w-4 h-4 mr-2" />
                Switch
              </Button>
            </div>
          </>
        ) : (
          <div className="aspect-video flex items-center justify-center text-gray-400">
            <div className="text-center">
              <Camera className="w-16 h-16 mx-auto mb-4" />
              <p className="text-lg mb-4">Webcam not active</p>
              <Button onClick={handleStart}>Start Webcam</Button>
            </div>
          </div>
        )}
      </div>
      {detections.length > 0 && (
        <div className="mt-4 p-4 bg-gray-50 rounded-lg">
          <p className="text-sm font-medium text-gray-700 mb-2">
            Detected Objects: {detections.length}
          </p>
          <div className="flex flex-wrap gap-2">
            {detections.map((det, idx) => (
              <span
                key={idx}
                className="px-2 py-1 bg-primary/10 text-primary rounded text-xs"
              >
                {det.class} ({(det.confidence * 100).toFixed(1)}%)
              </span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

