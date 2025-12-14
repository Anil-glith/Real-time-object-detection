import { DetectionHistoryItem, DetectionSettings } from '../types';

const STORAGE_KEYS = {
  SETTINGS: 'detection_settings',
  HISTORY: 'detection_history',
  THEME: 'theme',
} as const;

class StorageService {
  // Settings
  saveSettings(settings: DetectionSettings): void {
    localStorage.setItem(STORAGE_KEYS.SETTINGS, JSON.stringify(settings));
  }

  getSettings(): DetectionSettings | null {
    const data = localStorage.getItem(STORAGE_KEYS.SETTINGS);
    return data ? JSON.parse(data) : null;
  }

  // History
  saveDetection(item: DetectionHistoryItem): void {
    const history = this.getHistory();
    history.unshift(item);
    // Keep only last 100 items
    const limited = history.slice(0, 100);
    localStorage.setItem(STORAGE_KEYS.HISTORY, JSON.stringify(limited));
  }

  getHistory(): DetectionHistoryItem[] {
    const data = localStorage.getItem(STORAGE_KEYS.HISTORY);
    return data ? JSON.parse(data) : [];
  }

  deleteDetection(id: string): void {
    const history = this.getHistory();
    const filtered = history.filter((item) => item.id !== id);
    localStorage.setItem(STORAGE_KEYS.HISTORY, JSON.stringify(filtered));
  }

  clearHistory(): void {
    localStorage.removeItem(STORAGE_KEYS.HISTORY);
  }

  // Theme
  saveTheme(theme: 'light' | 'dark'): void {
    localStorage.setItem(STORAGE_KEYS.THEME, theme);
  }

  getTheme(): 'light' | 'dark' {
    const theme = localStorage.getItem(STORAGE_KEYS.THEME);
    return (theme as 'light' | 'dark') || 'light';
  }
}

export const storageService = new StorageService();

