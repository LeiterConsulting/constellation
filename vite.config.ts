import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  build: {
    outDir: 'dist',
    manifest: true,
    // Keep the browser targets used by Vite 7.
    target: ['chrome107', 'edge107', 'firefox104', 'safari16'],
    rolldownOptions: {
      output: { entryFileNames: 'constellation-[hash].js', assetFileNames: '[name]-[hash][extname]' },
    },
  },
});
