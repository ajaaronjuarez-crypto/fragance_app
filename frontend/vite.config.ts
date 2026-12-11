import { svelte } from '@sveltejs/vite-plugin-svelte';
import { defineConfig } from 'vitest/config';
import { VitePWA } from 'vite-plugin-pwa';

// FND-APP-07: the short commit SHA is injected at build time (Dockerfile build arg).
const appVersion = process.env.APP_VERSION ?? 'dev';

export default defineConfig({
  define: {
    __APP_VERSION__: JSON.stringify(appVersion),
  },
  build: {
    // Never inline assets as data: URIs into scripts; keeps the bundle CSP-friendly.
    assetsInlineLimit: 0,
    sourcemap: false,
  },
  plugins: [
    svelte(),
    VitePWA({
      // External registerSW.js file: an inline script would violate script-src 'self'.
      injectRegister: 'script',
      registerType: 'prompt',
      includeAssets: ['apple-touch-icon.png', 'favicon.svg'],
      manifest: {
        name: 'Personal Fragrance Advisor',
        short_name: 'Fragrance',
        description: 'Asesor personal de perfumería',
        lang: 'es',
        start_url: '/',
        scope: '/',
        display: 'standalone',
        background_color: '#1f1b24',
        theme_color: '#1f1b24',
        icons: [
          { src: 'pwa-192x192.png', sizes: '192x192', type: 'image/png' },
          { src: 'pwa-512x512.png', sizes: '512x512', type: 'image/png' },
          {
            src: 'pwa-512x512.png',
            sizes: '512x512',
            type: 'image/png',
            purpose: 'maskable',
          },
        ],
      },
      workbox: {
        // App shell only (plan.md §4.3). API responses are never cached by the SW.
        globPatterns: ['**/*.{js,css,html,svg,png,webmanifest}'],
        navigateFallback: '/index.html',
        navigateFallbackDenylist: [/^\/api\//, /^\/healthz/],
        runtimeCaching: [],
      },
    }),
  ],
  test: {
    include: ['src/**/*.test.ts'],
    environment: 'node',
  },
});
