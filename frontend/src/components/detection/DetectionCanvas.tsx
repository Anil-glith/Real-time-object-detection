import React, { useEffect, useRef } from 'react';
import { Detection } from '../../types';
import { drawDetections } from '../../utils/canvas.utils';

interface DetectionCanvasProps {
  imageSrc: string;
  detections: Detection[];
  className?: string;
}

export const DetectionCanvas: React.FC<DetectionCanvasProps> = ({
  imageSrc,
  detections,
  className = '',
}) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const imageRef = useRef<HTMLImageElement | null>(null);

  useEffect(() => {
    if (!canvasRef.current || !imageSrc) return;

    const img = new Image();
    img.crossOrigin = 'anonymous';
    img.onload = () => {
      imageRef.current = img;
      if (canvasRef.current) {
        drawDetections(canvasRef.current, img, detections);
      }
    };
    img.src = imageSrc;
  }, [imageSrc, detections]);

  return (
    <canvas
      ref={canvasRef}
      className={`w-full rounded-lg ${className}`}
      style={{ maxWidth: '100%', height: 'auto' }}
    />
  );
};

