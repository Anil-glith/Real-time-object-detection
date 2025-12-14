import { useState, useCallback } from 'react';
import { validateImageFile, validateVideoFile } from '../utils/validation.utils';

export function useFileUpload(
  type: 'image' | 'video',
  onFileSelect: (file: File) => void
) {
  const [preview, setPreview] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [file, setFile] = useState<File | null>(null);

  const handleFile = useCallback(
    (selectedFile: File) => {
      setError(null);

      const validation = type === 'image' 
        ? validateImageFile(selectedFile)
        : validateVideoFile(selectedFile);

      if (!validation.valid) {
        setError(validation.error || 'Invalid file');
        return;
      }

      setFile(selectedFile);

      // Create preview
      if (type === 'image') {
        const reader = new FileReader();
        reader.onload = (e) => {
          setPreview(e.target?.result as string);
        };
        reader.readAsDataURL(selectedFile);
      } else {
        const videoUrl = URL.createObjectURL(selectedFile);
        setPreview(videoUrl);
      }

      onFileSelect(selectedFile);
    },
    [type, onFileSelect]
  );

  const clear = useCallback(() => {
    setPreview(null);
    setFile(null);
    setError(null);
    if (preview && type === 'video') {
      URL.revokeObjectURL(preview);
    }
  }, [preview, type]);

  return {
    preview,
    file,
    error,
    handleFile,
    clear,
  };
}

