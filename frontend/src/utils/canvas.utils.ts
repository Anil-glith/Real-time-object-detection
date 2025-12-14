import { Detection } from '../types';

const CLASS_COLORS = [
  '#FF0000', '#00FF00', '#0000FF', '#FFFF00', '#FF00FF',
  '#00FFFF', '#800000', '#008000', '#000080', '#808000',
  '#800080', '#008080', '#C0C0C0', '#808080', '#FF9999',
  '#99FF99', '#9999FF', '#FFFF99', '#FF99FF', '#99FFFF',
];

export function drawDetections(
  canvas: HTMLCanvasElement,
  image: HTMLImageElement,
  detections: Detection[]
): void {
  const ctx = canvas.getContext('2d');
  if (!ctx) return;

  // Set canvas size to match image
  canvas.width = image.width;
  canvas.height = image.height;

  // Draw image
  ctx.drawImage(image, 0, 0);

  // Draw detections
  detections.forEach((detection) => {
    const [x1, y1, x2, y2] = detection.bbox;
    const color = detection.color || CLASS_COLORS[detection.class_id % CLASS_COLORS.length];

    // Draw bounding box
    ctx.strokeStyle = color;
    ctx.lineWidth = 3;
    ctx.strokeRect(x1, y1, x2 - x1, y2 - y1);

    // Draw label background
    const label = `${detection.class} ${(detection.confidence * 100).toFixed(1)}%`;
    ctx.font = '16px Arial';
    const textMetrics = ctx.measureText(label);
    const textWidth = textMetrics.width;
    const textHeight = 20;

    ctx.fillStyle = color;
    ctx.fillRect(x1, y1 - textHeight - 4, textWidth + 8, textHeight + 4);

    // Draw label text
    ctx.fillStyle = '#FFFFFF';
    ctx.fillText(label, x1 + 4, y1 - 6);
  });
}

export function drawDetectionsOnVideo(
  canvas: HTMLCanvasElement,
  video: HTMLVideoElement,
  detections: Detection[]
): void {
  const ctx = canvas.getContext('2d');
  if (!ctx) return;

  // Set canvas size to match video
  canvas.width = video.videoWidth;
  canvas.height = video.videoHeight;

  // Draw current video frame
  ctx.drawImage(video, 0, 0);

  // Draw detections
  detections.forEach((detection) => {
    const [x1, y1, x2, y2] = detection.bbox;
    const color = detection.color || CLASS_COLORS[detection.class_id % CLASS_COLORS.length];

    // Draw bounding box
    ctx.strokeStyle = color;
    ctx.lineWidth = 3;
    ctx.strokeRect(x1, y1, x2 - x1, y2 - y1);

    // Draw label
    const label = `${detection.class} ${(detection.confidence * 100).toFixed(1)}%`;
    ctx.font = '16px Arial';
    const textMetrics = ctx.measureText(label);
    const textWidth = textMetrics.width;
    const textHeight = 20;

    ctx.fillStyle = color;
    ctx.fillRect(x1, y1 - textHeight - 4, textWidth + 8, textHeight + 4);

    ctx.fillStyle = '#FFFFFF';
    ctx.fillText(label, x1 + 4, y1 - 6);
  });
}

export function clearCanvas(canvas: HTMLCanvasElement): void {
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  ctx.clearRect(0, 0, canvas.width, canvas.height);
}

