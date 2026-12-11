import { vitePreprocess } from '@sveltejs/vite-plugin-svelte';

export default {
  preprocess: vitePreprocess(),
  compilerOptions: {
    // Component CSS goes to external .css files so the CSP can keep style-src 'self'.
    css: 'external',
  },
};
