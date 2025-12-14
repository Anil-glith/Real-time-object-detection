export type ModelType = 'yolov8n' | 'yolov8s' | 'yolov8m' | 'yolov8l' | 'yolov8x';

export interface StatsCard {
  title: string;
  value: string | number;
  change?: number;
  trend?: 'up' | 'down' | 'neutral';
  icon?: React.ReactNode;
}

export interface ChartData {
  name: string;
  value: number;
  color?: string;
}

export interface DashboardData {
  totalDetections: number;
  uniqueObjects: number;
  averageConfidence: number;
  detectionsByClass: Record<string, number>;
  detectionsByDate: Record<string, number>;
  recentDetections: any[];
}

