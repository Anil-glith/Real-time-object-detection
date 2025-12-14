import React from 'react';
import { Detection, DetectionResult } from '../../types';
import { Download, Clock, Target } from 'lucide-react';
import { Button } from '../common/Button';
import { Card } from '../common/Card';

interface DetectionResultsProps {
  result: DetectionResult;
  onDownload?: () => void;
}

export const DetectionResults: React.FC<DetectionResultsProps> = ({ result, onDownload }) => {
  const objectCounts = result.detections.reduce((acc, det) => {
    acc[det.class] = (acc[det.class] || 0) + 1;
    return acc;
  }, {} as Record<string, number>);

  const averageConfidence =
    result.detections.reduce((sum, det) => sum + det.confidence, 0) /
    (result.detections.length || 1);

  return (
    <div className="space-y-6">
      {/* Statistics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Card>
          <div className="flex items-center gap-3">
            <Target className="w-8 h-8 text-primary" />
            <div>
              <p className="text-sm text-gray-600">Total Objects</p>
              <p className="text-2xl font-bold text-gray-800">{result.detections.length}</p>
            </div>
          </div>
        </Card>
        <Card>
          <div className="flex items-center gap-3">
            <Target className="w-8 h-8 text-success" />
            <div>
              <p className="text-sm text-gray-600">Unique Classes</p>
              <p className="text-2xl font-bold text-gray-800">{Object.keys(objectCounts).length}</p>
            </div>
          </div>
        </Card>
        <Card>
          <div className="flex items-center gap-3">
            <Clock className="w-8 h-8 text-warning" />
            <div>
              <p className="text-sm text-gray-600">Processing Time</p>
              <p className="text-2xl font-bold text-gray-800">
                {(result.processingTime * 1000).toFixed(0)}ms
              </p>
            </div>
          </div>
        </Card>
      </div>

      {/* Object Counts */}
      {Object.keys(objectCounts).length > 0 && (
        <Card title="Detected Objects">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            {Object.entries(objectCounts).map(([className, count]) => (
              <div
                key={className}
                className="p-3 bg-gray-50 rounded-lg text-center"
              >
                <p className="font-semibold text-gray-800">{className}</p>
                <p className="text-2xl font-bold text-primary">{count}</p>
              </div>
            ))}
          </div>
        </Card>
      )}

      {/* Detection List */}
      <Card title="Detection Details">
        <div className="space-y-2 max-h-96 overflow-y-auto">
          {result.detections.map((detection, idx) => (
            <div
              key={idx}
              className="flex items-center justify-between p-3 bg-gray-50 rounded-lg"
            >
              <div className="flex items-center gap-3">
                <div
                  className="w-4 h-4 rounded"
                  style={{
                    backgroundColor:
                      detection.color || `hsl(${(idx * 137.5) % 360}, 70%, 50%)`,
                  }}
                />
                <div>
                  <p className="font-medium text-gray-800">{detection.class}</p>
                  <p className="text-sm text-gray-600">
                    Confidence: {(detection.confidence * 100).toFixed(1)}%
                  </p>
                </div>
              </div>
              <div className="text-sm text-gray-500">
                {detection.bbox.map((coord) => coord.toFixed(0)).join(', ')}
              </div>
            </div>
          ))}
        </div>
      </Card>

      {/* Download Button */}
      {onDownload && (
        <div className="flex justify-center">
          <Button variant="primary" size="lg" onClick={onDownload}>
            <Download className="w-5 h-5 mr-2" />
            Download Results
          </Button>
        </div>
      )}
    </div>
  );
};

