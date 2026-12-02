import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { defineConfig } from 'vitest/config'
import { searchForWorkspaceRoot } from 'vite'

export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    port: 5173, strictPort: true,
    fs: { allow: [searchForWorkspaceRoot('.'), decodeURIComponent(new URL('../evaluation/results-kaggle/', import.meta.url).pathname)] },
  },
  test: { environment: 'jsdom', setupFiles: ['./src/test-setup.ts'] },
})
