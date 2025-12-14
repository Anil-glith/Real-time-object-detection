import { DetectionResult, DetectionSettings, VideoProcessingState } from './detection.types';

export interface APIResponse<T = any> {
  success: boolean;
  data?: T;
  error?: string;
  message?: string;
}

export interface ImageDetectionRequest {
  image: File;
  settings: DetectionSettings;
}

export interface VideoDetectionRequest {
  video: File;
  settings: DetectionSettings;
}

export interface ModelInfo {
  id: string;
  name: string;
  size: string;
  speed: string;
  accuracy: string;
  description: string;
}

export interface HealthCheckResponse {
  status: 'healthy' | 'degraded' | 'down';
  version: string;
  models: string[];
  uptime: number;
}

export interface WebSocketMessage {
  type: 'detection' | 'progress' | 'error' | 'complete';
  data: any;
  timestamp: string;
}

