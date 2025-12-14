# 🎯 YOLO Object Detection - Web Frontend

A modern, production-ready web frontend for real-time object detection using YOLOv8. Built with React, TypeScript, and Tailwind CSS.

## ✨ Features

- 📸 **Image Detection** - Upload and detect objects in images
- 🎥 **Video Processing** - Process video files frame by frame
- 📹 **Live Webcam** - Real-time detection from webcam feed
- ⚙️ **Configurable Settings** - Adjust model, confidence threshold, and more
- 📊 **Statistics Dashboard** - View detection counts and performance metrics
- 💾 **Detection History** - Save and review past detections
- 🎨 **Modern UI** - Beautiful, responsive design with Tailwind CSS
- ⚡ **Fast Performance** - Optimized for speed and efficiency

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ and npm/yarn
- Backend API running (see main project README)

### Installation

```bash
# Install dependencies
npm install

# Copy environment variables
cp .env.example .env

# Edit .env file with your API URL
# VITE_API_URL=http://localhost:8000
```

### Development

```bash
# Start development server
npm run dev

# The app will be available at http://localhost:3000
```

### Build

```bash
# Build for production
npm run build

# Preview production build
npm run preview
```

## 📁 Project Structure

```
frontend/
├── src/
│   ├── components/      # React components
│   │   ├── common/      # Reusable UI components
│   │   ├── detection/   # Detection-specific components
│   │   ├── layout/      # Layout components
│   │   └── settings/    # Settings components
│   ├── hooks/           # Custom React hooks
│   ├── pages/           # Page components
│   ├── services/        # API and service layers
│   ├── types/           # TypeScript type definitions
│   ├── utils/           # Utility functions
│   └── styles/          # Global styles
├── public/              # Static assets
└── dist/               # Build output
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```bash
# API Configuration
VITE_API_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000

# Feature Flags
VITE_ENABLE_WEBCAM=true
VITE_ENABLE_VIDEO=true
VITE_MAX_FILE_SIZE=50

# Analytics (optional)
VITE_GA_ID=G-XXXXXXXXXX
```

## 🎨 Customization

### Colors

Edit `tailwind.config.js` to customize the color scheme:

```javascript
colors: {
  primary: '#3b82f6',    // Blue
  secondary: '#8b5cf6',  // Purple
  success: '#10b981',    // Green
  warning: '#f59e0b',    // Orange
  error: '#ef4444',      // Red
}
```

### Styling

- Global styles: `src/styles/globals.css`
- Tailwind config: `tailwind.config.js`
- Component styles: Inline Tailwind classes

## 📦 Deployment

### Vercel

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel --prod
```

### Netlify

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Deploy
netlify deploy --prod
```

### Docker

```bash
# Build image
docker build -t yolo-frontend .

# Run container
docker run -p 3000:80 yolo-frontend
```

### AWS S3 + CloudFront

```bash
# Build project
npm run build

# Upload to S3
aws s3 sync dist/ s3://your-bucket-name

# Create CloudFront distribution (via AWS Console)
```

## 🧪 Testing

```bash
# Run tests
npm test

# Run tests in watch mode
npm test -- --watch
```

## 📚 API Integration

The frontend expects the following backend API endpoints:

- `POST /api/detect/image` - Image detection
- `POST /api/detect/video` - Video processing
- `GET /api/models` - List available models
- `GET /api/history` - Get detection history
- `WS /ws/detect/stream` - WebSocket for real-time detection

See `src/services/api.ts` for API implementation details.

## 🐛 Troubleshooting

### CORS Issues

Make sure your backend API has CORS enabled and allows requests from your frontend domain.

### WebSocket Connection Failed

- Check that `VITE_WS_URL` is set correctly
- Verify backend WebSocket server is running
- Check browser console for connection errors

### Build Errors

- Clear `node_modules` and reinstall: `rm -rf node_modules && npm install`
- Clear build cache: `rm -rf dist`
- Check Node.js version: `node --version` (should be 18+)

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- [Ultralytics](https://ultralytics.com/) for YOLOv8
- [React](https://react.dev/) for the UI framework
- [Tailwind CSS](https://tailwindcss.com/) for styling
- [Vite](https://vitejs.dev/) for the build tool

---

**Made with ❤️ for real-time object detection**

