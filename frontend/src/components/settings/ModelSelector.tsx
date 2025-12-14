import React from 'react';
import { ModelType } from '../../types';

interface ModelSelectorProps {
  value: ModelType;
  onChange: (model: ModelType) => void;
}

const models = [
  { id: 'yolov8n', name: 'YOLOv8 Nano', description: 'Fastest, smallest model' },
  { id: 'yolov8s', name: 'YOLOv8 Small', description: 'Balanced speed and accuracy' },
  { id: 'yolov8m', name: 'YOLOv8 Medium', description: 'Better accuracy' },
  { id: 'yolov8l', name: 'YOLOv8 Large', description: 'High accuracy' },
  { id: 'yolov8x', name: 'YOLOv8 XLarge', description: 'Highest accuracy' },
] as const;

export const ModelSelector: React.FC<ModelSelectorProps> = ({ value, onChange }) => {
  return (
    <div className="space-y-2">
      <label className="block text-sm font-medium text-gray-700">Model</label>
      <select
        value={value}
        onChange={(e) => onChange(e.target.value as ModelType)}
        className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
      >
        {models.map((model) => (
          <option key={model.id} value={model.id}>
            {model.name} - {model.description}
          </option>
        ))}
      </select>
    </div>
  );
};

