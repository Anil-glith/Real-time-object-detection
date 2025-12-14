import { useState, useCallback } from 'react';
import { DetectionResult, DetectionSettings, ImageDetectionRequest, VideoDetectionRequest } from '../types';
import { apiService } from '../services/api';

export function useDetection() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<DetectionResult | null>(null);

  const detectImage = useCallback(async (request: ImageDetectionRequest) => {
    setLoading(true);
    setError(null);
    try {
      const detectionResult = await apiService.detectImage(request);
      setResult(detectionResult);
      return detectionResult;
    } catch (err: any) {
      const errorMessage = err.response?.data?.error || err.message || 'Detection failed';
      setError(errorMessage);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  const detectVideo = useCallback(async (request: VideoDetectionRequest) => {
    setLoading(true);
    setError(null);
    try {
      const { jobId } = await apiService.detectVideo(request);
      return jobId;
    } catch (err: any) {
      const errorMessage = err.response?.data?.error || err.message || 'Video processing failed';
      setError(errorMessage);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  const reset = useCallback(() => {
    setResult(null);
    setError(null);
    setLoading(false);
  }, []);

  return {
    detectImage,
    detectVideo,
    loading,
    error,
    result,
    reset,
  };
}

