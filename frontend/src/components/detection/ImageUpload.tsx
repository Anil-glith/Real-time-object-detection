import React from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, X } from 'lucide-react';
import { useFileUpload } from '../../hooks/useFileUpload';

interface ImageUploadProps {
  onUpload: (file: File) => void;
  maxSize?: number; // MB
  preview?: string | null;
  onClear?: () => void;
}

export const ImageUpload: React.FC<ImageUploadProps> = ({
  onUpload,
  maxSize = 10,
  preview,
  onClear,
}) => {
  const { handleFile, error: validationError } = useFileUpload('image', onUpload);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop: (acceptedFiles) => {
      if (acceptedFiles[0]) {
        handleFile(acceptedFiles[0]);
      }
    },
    accept: {
      'image/*': ['.png', '.jpg', '.jpeg', '.gif', '.webp'],
    },
    maxSize: maxSize * 1024 * 1024,
    multiple: false,
  });

  if (preview) {
    return (
      <div className="relative">
        <img src={preview} alt="Preview" className="w-full rounded-lg shadow-lg" />
        {onClear && (
          <button
            onClick={onClear}
            className="absolute top-2 right-2 p-2 bg-white rounded-full shadow-lg hover:bg-gray-100 transition-colors"
          >
            <X className="w-5 h-5 text-gray-600" />
          </button>
        )}
      </div>
    );
  }

  return (
    <div className="w-full">
      <div
        {...getRootProps()}
        className={`
          border-2 border-dashed rounded-lg p-12 text-center cursor-pointer
          transition-colors duration-200
          ${
            isDragActive
              ? 'border-primary bg-primary/10'
              : 'border-gray-300 hover:border-primary'
          }
        `}
      >
        <input {...getInputProps()} />
        <Upload className="w-12 h-12 mx-auto mb-4 text-gray-400" />
        <p className="text-lg font-medium text-gray-700 mb-2">
          {isDragActive ? 'Drop the image here' : 'Drag & drop an image, or click to select'}
        </p>
        <p className="text-sm text-gray-500">
          PNG, JPG, GIF, WebP up to {maxSize}MB
        </p>
      </div>
      {validationError && (
        <p className="mt-2 text-sm text-error">{validationError}</p>
      )}
    </div>
  );
};

