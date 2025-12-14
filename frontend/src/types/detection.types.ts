export interface Detection {
  bbox: [number, number, number, number]; // [x1, y1, x2, y2]
  class: string;
  confidence: number;
  class_id: number;
  color?: string;
}

export interface DetectionResult {
  image?: string; // Base64 or URL
  video?: string; // URL
  detections: Detection[];
  processingTime: number;
  fps: number;
  timestamp: string;
}

export interface DetectionSettings {
  model: 'yolov8n' | 'yolov8s' | 'yolov8m' | 'yolov8l' | 'yolov8x';
  confidenceThreshold: number; // 0-1
  enabledClasses: string[]; // COCO classes
  alertClasses: string[]; // Classes that trigger alerts
  zones: DetectionZone[];
  saveDetections: boolean;
}

export interface DetectionZone {
  id: string;
  name: string;
  coordinates: [number, number, number, number]; // [x1, y1, x2, y2]
  active: boolean;
  alertOnEntry: boolean;
  triggerClasses?: string[];
}

export interface VideoProcessingState {
  status: 'idle' | 'uploading' | 'processing' | 'complete' | 'error';
  progress: number; // 0-100
  currentFrame: number;
  totalFrames: number;
  estimatedTime: number; // seconds remaining
  error?: string;
}

export interface DetectionHistoryItem {
  id: string;
  timestamp: Date;
  type: 'image' | 'video' | 'webcam';
  thumbnail: string;
  detections: Detection[];
  settings: DetectionSettings;
  processingTime: number;
}

export interface HistoryFilters {
  dateRange?: [Date, Date];
  type?: 'all' | 'image' | 'video' | 'webcam';
  minConfidence?: number;
  classes?: string[];
}

