import React from 'react';
import { Card } from '../components/common/Card';
import { Clock, Image, Video, Camera, Trash2 } from 'lucide-react';
import { storageService } from '../services/storage.service';
import { DetectionHistoryItem } from '../types';
import { format } from 'date-fns';
import { Button } from '../components/common/Button';

export const History: React.FC = () => {
  const [history, setHistory] = React.useState<DetectionHistoryItem[]>([]);

  React.useEffect(() => {
    const items = storageService.getHistory();
    setHistory(items);
  }, []);

  const handleDelete = (id: string) => {
    storageService.deleteDetection(id);
    setHistory(storageService.getHistory());
  };

  const getTypeIcon = (type: string) => {
    switch (type) {
      case 'image':
        return <Image className="w-5 h-5" />;
      case 'video':
        return <Video className="w-5 h-5" />;
      case 'webcam':
        return <Camera className="w-5 h-5" />;
      default:
        return <Image className="w-5 h-5" />;
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Detection History</h1>
        <p className="text-gray-600">View your past detections</p>
      </div>

      {history.length === 0 ? (
        <Card className="text-center py-12">
          <Clock className="w-16 h-16 mx-auto mb-4 text-gray-400" />
          <p className="text-gray-600">No detection history yet</p>
        </Card>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {history.map((item) => (
            <Card key={item.id} className="relative">
              <img
                src={item.thumbnail}
                alt="Detection"
                className="w-full h-48 object-cover rounded-lg mb-4"
              />
              <div className="flex items-center gap-2 mb-2">
                {getTypeIcon(item.type)}
                <span className="text-sm font-medium text-gray-700 capitalize">{item.type}</span>
              </div>
              <p className="text-sm text-gray-600 mb-2">
                {format(new Date(item.timestamp), 'PPp')}
              </p>
              <p className="text-sm text-gray-600 mb-4">
                {item.detections.length} objects detected
              </p>
              <Button
                variant="error"
                size="sm"
                onClick={() => handleDelete(item.id)}
                className="w-full"
              >
                <Trash2 className="w-4 h-4 mr-2" />
                Delete
              </Button>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
};

