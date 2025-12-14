import React, { useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { ImageUpload } from '../components/detection/ImageUpload';
import { WebcamDetection } from '../components/detection/WebcamDetection';
import { DetectionCanvas } from '../components/detection/DetectionCanvas';
import { DetectionResults } from '../components/detection/DetectionResults';
import { SettingsPanel } from '../components/settings/SettingsPanel';
import { useDetection } from '../hooks/useDetection';
import { useFileUpload } from '../hooks/useFileUpload';
import { DetectionSettings, Detection } from '../types';
import { Button } from '../components/common/Button';
import { Loading } from '../components/common/Loading';
import { Card } from '../components/common/Card';
import { Image, Camera, Video } from 'lucide-react';
import { downloadImage } from '../utils/image.utils';

const defaultSettings: DetectionSettings = {
  model: 'yolov8n',
  confidenceThreshold: 0.5,
  enabledClasses: [],
  alertClasses: [],
  zones: [],
  saveDetections: false,
};

export const Detection: React.FC = () => {
  const [searchParams] = useSearchParams();
  const mode = searchParams.get('mode') || 'image';
  const [activeMode, setActiveMode] = useState<'image' | 'video' | 'webcam'>(mode as any || 'image');
  const [settings, setSettings] = useState<DetectionSettings>(defaultSettings);
  const [imagePreview, setImagePreview] = useState<string | null>(null);
  const [detections, setDetections] = useState<Detection[]>([]);

  const { detectImage, loading, error, result, reset } = useDetection();
  const { preview, file, handleFile, clear } = useFileUpload('image', (file) => {
    setImagePreview(null);
  });

  const handleImageUpload = async (file: File) => {
    reset();
    const base64 = await new Promise<string>((resolve) => {
      const reader = new FileReader();
      reader.onload = () => resolve(reader.result as string);
      reader.readAsDataURL(file);
    });
    setImagePreview(base64);
  };

  const handleDetect = async () => {
    if (!file) return;

    try {
      const result = await detectImage({
        image: file,
        settings,
      });
      setDetections(result.detections);
    } catch (err) {
      console.error('Detection error:', err);
    }
  };

  const handleDownload = () => {
    if (imagePreview && result) {
      // Create canvas with detections
      const canvas = document.createElement('canvas');
      const img = new Image();
      img.onload = () => {
        canvas.width = img.width;
        canvas.height = img.height;
        const ctx = canvas.getContext('2d');
        if (ctx) {
          ctx.drawImage(img, 0, 0);
          // Draw detections (simplified - you'd use your canvas utils)
          result.detections.forEach((det) => {
            const [x1, y1, x2, y2] = det.bbox;
            ctx.strokeStyle = '#3b82f6';
            ctx.lineWidth = 3;
            ctx.strokeRect(x1, y1, x2 - x1, y2 - y1);
            ctx.fillStyle = '#3b82f6';
            ctx.fillRect(x1, y1 - 20, 200, 20);
            ctx.fillStyle = '#fff';
            ctx.font = '16px Arial';
            ctx.fillText(`${det.class} ${(det.confidence * 100).toFixed(1)}%`, x1 + 5, y1 - 5);
          });
          downloadImage(canvas.toDataURL(), `detection_${Date.now()}.png`);
        }
      };
      img.src = imagePreview;
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Object Detection</h1>
        <p className="text-gray-600">Detect objects in images, videos, or live webcam feeds</p>
      </div>

      {/* Mode Selector */}
      <div className="flex gap-2 mb-6">
        <Button
          variant={activeMode === 'image' ? 'primary' : 'outline'}
          onClick={() => setActiveMode('image')}
        >
          <Image className="w-4 h-4 mr-2" />
          Image
        </Button>
        <Button
          variant={activeMode === 'video' ? 'primary' : 'outline'}
          onClick={() => setActiveMode('video')}
          disabled={import.meta.env.VITE_ENABLE_VIDEO !== 'true'}
        >
          <Video className="w-4 h-4 mr-2" />
          Video
        </Button>
        <Button
          variant={activeMode === 'webcam' ? 'primary' : 'outline'}
          onClick={() => setActiveMode('webcam')}
          disabled={import.meta.env.VITE_ENABLE_WEBCAM !== 'true'}
        >
          <Camera className="w-4 h-4 mr-2" />
          Webcam
        </Button>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Main Content */}
        <div className="lg:col-span-2 space-y-6">
          {activeMode === 'image' && (
            <>
              <Card>
                <ImageUpload
                  onUpload={handleImageUpload}
                  preview={preview || imagePreview}
                  onClear={() => {
                    clear();
                    setImagePreview(null);
                    reset();
                  }}
                />
              </Card>

              {preview && (
                <Card>
                  <div className="flex justify-between items-center mb-4">
                    <h3 className="text-lg font-semibold">Preview</h3>
                    <Button onClick={handleDetect} loading={loading} disabled={!file}>
                      Detect Objects
                    </Button>
                  </div>
                  {imagePreview && detections.length > 0 && (
                    <DetectionCanvas imageSrc={imagePreview} detections={detections} />
                  )}
                  {imagePreview && detections.length === 0 && (
                    <img src={imagePreview} alt="Preview" className="w-full rounded-lg" />
                  )}
                </Card>
              )}

              {error && (
                <Card className="bg-error/10 border-error">
                  <p className="text-error">{error}</p>
                </Card>
              )}

              {result && (
                <DetectionResults result={result} onDownload={handleDownload} />
              )}
            </>
          )}

          {activeMode === 'webcam' && (
            <Card>
              <WebcamDetection onDetection={setDetections} />
            </Card>
          )}

          {activeMode === 'video' && (
            <Card>
              <div className="text-center py-12 text-gray-500">
                <Video className="w-16 h-16 mx-auto mb-4" />
                <p>Video processing coming soon</p>
              </div>
            </Card>
          )}
        </div>

        {/* Settings Sidebar */}
        <div>
          <SettingsPanel
            settings={settings}
            onChange={(newSettings) => setSettings({ ...settings, ...newSettings })}
          />
        </div>
      </div>
    </div>
  );
};

