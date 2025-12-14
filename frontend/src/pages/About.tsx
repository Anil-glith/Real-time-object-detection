import React from 'react';
import { Card } from '../components/common/Card';
import { Target, Zap, TrendingUp, Code } from 'lucide-react';

export const About: React.FC = () => {
  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="text-center mb-12">
        <h1 className="text-4xl font-bold text-gray-900 mb-4">About YOLO Detection</h1>
        <p className="text-xl text-gray-600">
          Real-time object detection powered by YOLOv8
        </p>
      </div>

      <Card className="mb-8">
        <h2 className="text-2xl font-semibold mb-4">What is YOLO?</h2>
        <p className="text-gray-700 mb-4">
          YOLO (You Only Look Once) is a state-of-the-art, real-time object detection system. It can
          detect and classify objects in images and videos with remarkable speed and accuracy.
        </p>
        <p className="text-gray-700">
          This application uses YOLOv8, the latest version of the YOLO architecture, which
          provides improved accuracy and speed compared to previous versions.
        </p>
      </Card>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
        <Card>
          <Target className="w-8 h-8 text-primary mb-4" />
          <h3 className="text-xl font-semibold mb-2">80+ Object Classes</h3>
          <p className="text-gray-600">
            Detect people, vehicles, animals, and everyday objects with high accuracy
          </p>
        </Card>
        <Card>
          <Zap className="w-8 h-8 text-warning mb-4" />
          <h3 className="text-xl font-semibold mb-2">Real-Time Processing</h3>
          <p className="text-gray-600">
            Process images and videos at 20-60 FPS depending on your hardware
          </p>
        </Card>
        <Card>
          <TrendingUp className="w-8 h-8 text-success mb-4" />
          <h3 className="text-xl font-semibold mb-2">High Accuracy</h3>
          <p className="text-gray-600">
            Achieve 95%+ accuracy with the right model and settings
          </p>
        </Card>
        <Card>
          <Code className="w-8 h-8 text-secondary mb-4" />
          <h3 className="text-xl font-semibold mb-2">Open Source</h3>
          <p className="text-gray-600">
            Built with open-source technologies and frameworks
          </p>
        </Card>
      </div>

      <Card>
        <h2 className="text-2xl font-semibold mb-4">Technology Stack</h2>
        <ul className="space-y-2 text-gray-700">
          <li>• <strong>Frontend:</strong> React, TypeScript, Tailwind CSS</li>
          <li>• <strong>Backend:</strong> Python, FastAPI, YOLOv8</li>
          <li>• <strong>AI Model:</strong> Ultralytics YOLOv8</li>
          <li>• <strong>Deployment:</strong> Vercel, Netlify, or AWS</li>
        </ul>
      </Card>
    </div>
  );
};

