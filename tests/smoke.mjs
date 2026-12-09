import { chromium } from 'playwright';

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage();
const pageErrors = [];

page.on('pageerror', error => pageErrors.push(error.message));

try {
  const response = await page.goto('http://127.0.0.1:4173/index.html', {
    waitUntil: 'load',
    timeout: 15000,
  });

  if (!response || !response.ok()) {
    throw new Error(`Game page failed to load: HTTP ${response?.status() ?? 'no response'}`);
  }

  const title = await page.title();
  if (!title.includes('OMNIUS')) {
    throw new Error(`Unexpected page title: ${title}`);
  }

  const canvas = page.locator('#game');
  await canvas.waitFor({ state: 'visible' });

  const dimensions = await canvas.evaluate(element => ({
    width: element.width,
    height: element.height,
    has2dContext: Boolean(element.getContext('2d')),
  }));

  if (dimensions.width !== 960 || dimensions.height !== 540 || !dimensions.has2dContext) {
    throw new Error(`Canvas setup failed: ${JSON.stringify(dimensions)}`);
  }

  if (await page.locator('#hp').textContent() !== '100') {
    throw new Error('Initial player health HUD should display 100.');
  }

  // Confirm that the keyboard special action reaches the game and updates its HUD.
  await page.keyboard.press('e');
  await page.waitForFunction(() => {
    const status = document.querySelector('#atomic')?.textContent ?? '';
    return status !== 'READY' && status.length > 0;
  }, null, { timeout: 3000 });

  // Restart should restore the initial HUD state.
  await page.keyboard.press('r');
  await page.waitForFunction(() => document.querySelector('#atomic')?.textContent === 'READY', null, {
    timeout: 3000,
  });

  if (pageErrors.length) {
    throw new Error(`Browser runtime errors: ${pageErrors.join(' | ')}`);
  }

  console.log('OMNIUS browser smoke test passed: page, canvas, HUD, Atomic input, and restart.');
} finally {
  await browser.close();
}
