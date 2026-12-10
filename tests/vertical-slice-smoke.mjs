import { chromium } from 'playwright';

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
const errors = [];
page.on('pageerror', error => errors.push(error.message));

try {
  const response = await page.goto('http://127.0.0.1:4173/playtest/vertical-slice/index.html', { waitUntil: 'load' });
  if (!response?.ok()) throw new Error('Vertical slice failed to load.');
  if (!(await page.title()).includes('The First Breach')) throw new Error('Unexpected vertical-slice title.');
  const canvas = page.locator('#game');
  await canvas.waitFor({ state: 'visible' });
  const dims = await canvas.evaluate(el => [el.width, el.height, Boolean(el.getContext('2d'))]);
  if (dims[0] !== 960 || dims[1] !== 540 || !dims[2]) throw new Error('Game canvas is not initialized correctly.');
  if (!(await page.locator('#intro').isVisible())) throw new Error('Intro screen should appear before play.');
  await page.locator('#start').click();
  await page.waitForFunction(() => document.querySelector('#intro')?.hidden === true);
  const x0 = Number(await canvas.getAttribute('data-player-x'));
  await page.keyboard.down('d');
  await page.waitForTimeout(250);
  await page.keyboard.up('d');
  const x1 = Number(await canvas.getAttribute('data-player-x'));
  if (!(x1 > x0 + 15)) throw new Error(`Movement did not advance player: ${x0} -> ${x1}`);
  const y0 = Number(await canvas.getAttribute('data-player-y'));
  await page.keyboard.press('Space');
  await page.waitForTimeout(140);
  const y1 = Number(await canvas.getAttribute('data-player-y'));
  if (!(y1 < y0 - 12)) throw new Error(`Jump did not lift player: ${y0} -> ${y1}`);
  await page.keyboard.press('j');
  await page.keyboard.press('k');
  if (errors.length) throw new Error('Browser runtime errors: ' + errors.join(' | '));
  console.log('Vertical slice smoke test passed: page, intro, movement, jump, light/heavy attack input, and canvas runtime.');
} finally {
  await browser.close();
}
