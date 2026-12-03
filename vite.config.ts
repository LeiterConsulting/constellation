import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  plugins: [{
    name: 'splunk-lodash-commonjs',
    apply: 'build',
    transform(code, id) {
      if (!id.endsWith('/node_modules/lodash/lodash.js')) return;
      // Keep Lodash on its CommonJS branch when Splunk Web supplies RequireJS.
      return `var define;\n${code}`;
    },
  }],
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
