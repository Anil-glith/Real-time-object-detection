import { useEffect, useState, useCallback, useRef } from 'react';
import { wsService } from '../services/websocket';
import { Detection } from '../types';

export function useWebSocket(path: string = '/ws/detect/stream') {
  const [isConnected, setIsConnected] = useState(false);
  const [detections, setDetections] = useState<Detection[]>([]);
  const [fps, setFps] = useState(0);
  const [error, setError] = useState<string | null>(null);
  const reconnectTimeoutRef = useRef<NodeJS.Timeout>();

  useEffect(() => {
    let mounted = true;

    const connect = async () => {
      try {
        await wsService.connect(path);
        if (mounted) {
          setIsConnected(true);
          setError(null);
        }
      } catch (err: any) {
        if (mounted) {
          setIsConnected(false);
          setError(err.message || 'Failed to connect');
        }
      }
    };

    connect();

    // Listen for detection messages
    const handleDetection = (data: { detections: Detection[]; fps?: number }) => {
      if (mounted) {
        setDetections(data.detections || []);
        if (data.fps !== undefined) {
          setFps(data.fps);
        }
      }
    };

    wsService.on('detection', handleDetection);

    // Listen for errors
    const handleError = (data: { message: string }) => {
      if (mounted) {
        setError(data.message);
      }
    };

    wsService.on('error', handleError);

    return () => {
      mounted = false;
      wsService.off('detection', handleDetection);
      wsService.off('error', handleError);
      if (reconnectTimeoutRef.current) {
        clearTimeout(reconnectTimeoutRef.current);
      }
    };
  }, [path]);

  const send = useCallback((data: any) => {
    wsService.send(data);
  }, []);

  const disconnect = useCallback(() => {
    wsService.disconnect();
    setIsConnected(false);
  }, []);

  return {
    isConnected,
    detections,
    fps,
    error,
    send,
    disconnect,
  };
}

