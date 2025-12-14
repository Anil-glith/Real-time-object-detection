/// <reference types="vite/client" />

interface ImportMetaEnv {
  readonly VITE_API_URL: string
  readonly VITE_WS_URL: string
  readonly VITE_ENABLE_WEBCAM: string
  readonly VITE_ENABLE_VIDEO: string
  readonly VITE_MAX_FILE_SIZE: string
  readonly VITE_GA_ID: string
  readonly VITE_APP_ENV: string
}

interface ImportMeta {
  readonly env: ImportMetaEnv
}

