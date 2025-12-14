import React from 'react';
import { DetectionSettings } from '../../types';
import { ModelSelector } from './ModelSelector';
import { ConfidenceSlider } from './ConfidenceSlider';
import { Card } from '../common/Card';
import { Settings } from 'lucide-react';

interface SettingsPanelProps {
  settings: DetectionSettings;
  onChange: (settings: Partial<DetectionSettings>) => void;
}

export const SettingsPanel: React.FC<SettingsPanelProps> = ({ settings, onChange }) => {
  return (
    <Card title="Detection Settings" className="sticky top-20">
      <div className="space-y-6">
        <ModelSelector
          value={settings.model}
          onChange={(model) => onChange({ model })}
        />
        <ConfidenceSlider
          value={settings.confidenceThreshold}
          onChange={(confidenceThreshold) => onChange({ confidenceThreshold })}
        />
        <div className="flex items-center justify-between">
          <label className="text-sm font-medium text-gray-700">
            Save Detections
          </label>
          <input
            type="checkbox"
            checked={settings.saveDetections}
            onChange={(e) => onChange({ saveDetections: e.target.checked })}
            className="w-4 h-4 text-primary border-gray-300 rounded focus:ring-primary"
          />
        </div>
      </div>
    </Card>
  );
};

