import axios, { AxiosInstance, AxiosError } from 'axios';
import { DetectionResult, DetectionSettings, ImageDetectionRequest, VideoDetectionRequest, ModelInfo, HealthCheckResponse, APIResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

class APIService {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor
    this.client.interceptors.request.use(
      (config) => {
        // Add auth token if available
        const token = localStorage.getItem('auth_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor
    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError) => {
        if (error.response?.status === 401) {
          // Handle unauthorized
          localStorage.removeItem('auth_token');
        }
        return Promise.reject(error);
      }
    );
  }

  async healthCheck(): Promise<HealthCheckResponse> {
    const response = await this.client.get<APIResponse<HealthCheckResponse>>('/api/health');
    return response.data.data!;
  }

  async detectImage(request: ImageDetectionRequest): Promise<DetectionResult> {
    const formData = new FormData();
    formData.append('image', request.image);
    formData.append('settings', JSON.stringify(request.settings));

    const response = await this.client.post<APIResponse<DetectionResult>>(
      '/api/detect/image',
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      }
    );

    return response.data.data!;
  }

  async detectVideo(request: VideoDetectionRequest): Promise<{ jobId: string }> {
    const formData = new FormData();
    formData.append('video', request.video);
    formData.append('settings', JSON.stringify(request.settings));

    const response = await this.client.post<APIResponse<{ jobId: string }>>(
      '/api/detect/video',
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      }
    );

    return response.data.data!;
  }

  async getVideoProgress(jobId: string): Promise<{ progress: number; status: string }> {
    const response = await this.client.get<APIResponse<{ progress: number; status: string }>>(
      `/api/detect/video/${jobId}/progress`
    );
    return response.data.data!;
  }

  async listModels(): Promise<ModelInfo[]> {
    const response = await this.client.get<APIResponse<ModelInfo[]>>('/api/models');
    return response.data.data || [];
  }

  async getModelInfo(modelId: string): Promise<ModelInfo> {
    const response = await this.client.get<APIResponse<ModelInfo>>(`/api/models/${modelId}`);
    return response.data.data!;
  }

  async getHistory(filters?: any): Promise<any[]> {
    const response = await this.client.get<APIResponse<any[]>>('/api/history', {
      params: filters,
    });
    return response.data.data || [];
  }

  async getDetection(id: string): Promise<any> {
    const response = await this.client.get<APIResponse<any>>(`/api/history/${id}`);
    return response.data.data!;
  }

  async deleteDetection(id: string): Promise<void> {
    await this.client.delete(`/api/history/${id}`);
  }

  async getSettings(): Promise<DetectionSettings> {
    const response = await this.client.get<APIResponse<DetectionSettings>>('/api/settings');
    return response.data.data!;
  }

  async updateSettings(settings: Partial<DetectionSettings>): Promise<DetectionSettings> {
    const response = await this.client.put<APIResponse<DetectionSettings>>(
      '/api/settings',
      settings
    );
    return response.data.data!;
  }
}

export const apiService = new APIService();

