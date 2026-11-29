const fs = require('fs');
const os = require('os');
const path = require('path');

function ensurePlaywrightBrowsersPath() {
  if (process.env.PLAYWRIGHT_BROWSERS_PATH) return;
  if (process.platform === 'darwin') {
    const defaultDir = path.join(os.homedir(), 'Library', 'Caches', 'ms-playwright');
    if (!fs.existsSync(defaultDir)) {
      const realHomeDir = path.join(os.userInfo().homedir, 'Library', 'Caches', 'ms-playwright');
      if (fs.existsSync(realHomeDir)) {
        process.env.PLAYWRIGHT_BROWSERS_PATH = realHomeDir;
      }
    }
  }
}

async function launchHeadlessChromium() {
  ensurePlaywrightBrowsersPath();
  let chromium;
  try {
    ({ chromium } = require('playwright'));
  } catch (error) {
    throw new Error('Playwright is required for headless Chromium rendering in this workspace');
  }

  // Use Playwright's headless shell with --no-sandbox so runs inside a macOS
  // Seatbelt CLI sandbox don't crash in nested sandbox_init or HIServices.
  const baseOptions = {
    headless: true,
    args: ['--no-sandbox']
  };
  if (process.env.CHROME && fs.existsSync(process.env.CHROME)) {
    return chromium.launch({ ...baseOptions, executablePath: process.env.CHROME });
  }
  return chromium.launch(baseOptions);
}

module.exports = { launchHeadlessChromium };
