import React from 'react';
import { Link } from 'react-router-dom';
import { Camera, Image, Video, Zap, Target, TrendingUp } from 'lucide-react';
import { Button } from '../components/common/Button';
import { Card } from '../components/common/Card';

export const Home: React.FC = () => {
  const features = [
    {
      icon: <Image className="w-8 h-8" />,
      title: 'Image Detection',
      description: 'Upload images and detect objects with high accuracy',
      link: '/detection?mode=image',
    },
    {
      icon: <Video className="w-8 h-8" />,
      title: 'Video Processing',
      description: 'Process video files frame by frame with detection',
      link: '/detection?mode=video',
    },
    {
      icon: <Camera className="w-8 h-8" />,
      title: 'Live Webcam',
      description: 'Real-time object detection from your webcam',
      link: '/detection?mode=webcam',
    },
  ];

  const stats = [
    { icon: <Target className="w-6 h-6" />, value: '80+', label: 'Object Classes' },
    { icon: <Zap className="w-6 h-6" />, value: '20-60', label: 'FPS' },
    { icon: <TrendingUp className="w-6 h-6" />, value: '95%+', label: 'Accuracy' },
  ];

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      {/* Hero Section */}
      <div className="text-center mb-16">
        <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
          Real-Time Object Detection
        </h1>
        <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
          Detect objects in images, videos, and live webcam feeds using state-of-the-art YOLOv8
          technology
        </p>
        <Link to="/detection">
          <Button size="lg" variant="primary">
            Get Started
          </Button>
        </Link>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-16">
        {stats.map((stat, idx) => (
          <Card key={idx} className="text-center">
            <div className="flex justify-center mb-3 text-primary">{stat.icon}</div>
            <div className="text-3xl font-bold text-gray-800 mb-1">{stat.value}</div>
            <div className="text-sm text-gray-600">{stat.label}</div>
          </Card>
        ))}
      </div>

      {/* Features */}
      <div className="mb-16">
        <h2 className="text-3xl font-bold text-center text-gray-900 mb-12">Features</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {features.map((feature, idx) => (
            <Card key={idx} className="text-center hover:shadow-lg transition-shadow">
              <div className="flex justify-center mb-4 text-primary">{feature.icon}</div>
              <h3 className="text-xl font-semibold text-gray-800 mb-2">{feature.title}</h3>
              <p className="text-gray-600 mb-4">{feature.description}</p>
              <Link to={feature.link}>
                <Button variant="outline" size="sm">
                  Try Now
                </Button>
              </Link>
            </Card>
          ))}
        </div>
      </div>

      {/* CTA Section */}
      <Card className="text-center bg-gradient-to-r from-primary to-secondary text-white">
        <h2 className="text-3xl font-bold mb-4">Ready to Start Detecting?</h2>
        <p className="text-lg mb-6 opacity-90">
          Upload an image, process a video, or use your webcam to detect objects in real-time
        </p>
        <Link to="/detection">
          <Button variant="outline" size="lg" className="bg-white text-primary hover:bg-gray-100">
            Start Detection
          </Button>
        </Link>
      </Card>
    </div>
  );
};

