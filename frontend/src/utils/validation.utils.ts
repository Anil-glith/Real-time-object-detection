export function validateImageFile(file: File): { valid: boolean; error?: string } {
  const maxSize = parseInt(import.meta.env.VITE_MAX_FILE_SIZE || '50') * 1024 * 1024; // MB to bytes
  const allowedTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif', 'image/webp'];

  if (!allowedTypes.includes(file.type)) {
    return {
      valid: false,
      error: 'Invalid file type. Please upload a JPEG, PNG, GIF, or WebP image.',
    };
  }

  if (file.size > maxSize) {
    return {
      valid: false,
      error: `File size exceeds ${import.meta.env.VITE_MAX_FILE_SIZE || 50}MB limit.`,
    };
  }

  return { valid: true };
}

export function validateVideoFile(file: File): { valid: boolean; error?: string } {
  const maxSize = parseInt(import.meta.env.VITE_MAX_FILE_SIZE || '50') * 1024 * 1024; // MB to bytes
  const allowedTypes = ['video/mp4', 'video/webm', 'video/ogg', 'video/quicktime'];

  if (!allowedTypes.includes(file.type)) {
    return {
      valid: false,
      error: 'Invalid file type. Please upload an MP4, WebM, or MOV video.',
    };
  }

  if (file.size > maxSize) {
    return {
      valid: false,
      error: `File size exceeds ${import.meta.env.VITE_MAX_FILE_SIZE || 50}MB limit.`,
    };
  }

  return { valid: true };
}

export function formatFileSize(bytes: number): string {
  if (bytes === 0) return '0 Bytes';
  const k = 1024;
  const sizes = ['Bytes', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

export function formatDuration(seconds: number): string {
  const mins = Math.floor(seconds / 60);
  const secs = Math.floor(seconds % 60);
  return `${mins}:${secs.toString().padStart(2, '0')}`;
}

