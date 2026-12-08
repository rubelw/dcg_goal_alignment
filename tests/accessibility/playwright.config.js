const path = require('node:path');
const { defineConfig } = require('@playwright/test');

const site = path.resolve(__dirname, process.env.PLAYBOOK_SITE_DIR || '../../docs');

module.exports = defineConfig({
  testMatch: 'reader.spec.js',
  use: {
    baseURL: 'http://127.0.0.1:8765',
    channel: process.env.PLAYWRIGHT_BROWSER_CHANNEL || undefined,
  },
  webServer: {
    command: 'python3 -m http.server 8765 --bind 127.0.0.1',
    cwd: site,
    url: 'http://127.0.0.1:8765/board-portal/',
  },
});
