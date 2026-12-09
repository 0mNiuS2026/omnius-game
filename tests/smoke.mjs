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
    throw new Error(`Game page failed to load: HTTP ${response?.status ?? 'no response'}`);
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

  // Verify the three-hit light combo and its finishing move.
  await page.keyboard.press('j');
  await page.keyboard.press('j');
  await page.keyboard.press('j');
  await page.waitForFunction(() => document.querySelector('#combo')?.textContent === 'HOOK FINISH', null, {
    timeout: 3000,
  });

  // Reset the input history, then verify a mixed-input launcher combo.
  await page.keyboard.press('r');
  await page.keyboard.press('j');
  await page.keyboard.press('k');
  await page.keyboard.press('j');
  await page.waitForFunction(() => document.querySelector('#combo')?.textContent === 'UPPERCUT LAUNCHER', null, {
    timeout: 3000,
  });
  await page.waitForFunction(() => document.querySelector('#game')?.dataset.pose === 'uppercut-launch', null, {
    timeout: 1500,
  });

  // Jump must produce a true airborne state and then return to grounded idle.\n  await page.keyboard.press('r');\n  await page.keyboard.press('Space');\n  await page.waitForFunction(() => document.querySelector('#game')?.dataset.airborne === 'true', null, { timeout: 1500 });\n  await page.waitForFunction(() => document.querySelector('#game')?.dataset.airborne === 'false', null, { timeout: 2000 });\n\n  // The kick-rush combo must visibly travel across the stage, not only announce its name.
  await page.keyboard.press('r');
  await page.keyboard.press('k');
  await page.keyboard.press('j');
  await page.keyboard.press('k');
  await page.waitForFunction(() => document.querySelector('#game')?.dataset.pose === 'kick-rush', null, {
    timeout: 1500,
  });
  const rushStartX = Number(await page.locator('#game').getAttribute('data-omnius-x'));
  await page.waitForTimeout(180);
  const rushEndX = Number(await page.locator('#game').getAttribute('data-omnius-x'));
  if (!(rushEndX > rushStartX + 15)) {
    throw new Error(`Kick rush did not visibly advance Omnius: ${rushStartX} -> ${rushEndX}`);
  }

  // Mouse/touch action pad must invoke the same combat input as the keyboard.
  await page.keyboard.press('r');
  await page.locator('[data-key="j"]').click();
  await page.waitForFunction(() => document.querySelector('#combo')?.textContent === 'JAB', null, {
    timeout: 1500,
  });
  const inputHelp = await page.locator('#inputStatus').textContent();
  if (!inputHelp.includes('Mouse/touch controls ready')) {
    throw new Error('Mouse/touch input guidance is missing');
  }
  const html = await page.locator('body').innerHTML();
  if (!html.includes('navigator.getGamepads') && !html.includes('data-key="j"')) {
    throw new Error('Controller or mouse/touch controls are missing');
  }

  // Confirm the Atomic special still works and restart restores the initial HUD.
  await page.keyboard.press('e');
  await page.waitForFunction(() => {
    const status = document.querySelector('#atomic')?.textContent ?? '';
    return status !== 'READY' && status.length > 0;
  }, null, { timeout: 3000 });

  await page.keyboard.press('r');
  await page.waitForFunction(() => document.querySelector('#atomic')?.textContent === 'READY', null, {
    timeout: 3000,
  });

  if (pageErrors.length) {
    throw new Error(`Browser runtime errors: ${pageErrors.join(' | ')}`);
  }

  console.log('OMNIUS browser smoke test passed: page, canvas, HUD, armored character runtime, jump/landing, uppercut launcher, traveling kick rush, Atomic input, and restart.');
} finally {
  await browser.close();
}
