import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'

export default defineConfig({
  base: './',
  plugins: [vue()],
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src')
    }
  },
  css: {
    preprocessorOptions: {
      scss: {
        additionalData: '$primary-color: #E64D00; $primary-light: #FF6B2C; $bg-color: #F8F8F8; $text-primary: #333333; $text-secondary: #666666; $text-muted: #999999; $white: #FFFFFF; $border-color: #E5E5E5; $success-color: #4CD964; $danger-color: #FF3B30;'
      }
    }
  },
  server: {
    port: 3000,
    open: true
  }
})
