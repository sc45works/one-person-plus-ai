const { chromium } = require('playwright');
const { pathToFileURL } = require('node:url');
const path = require('node:path');
const assert = require('node:assert/strict');

(async function check() {
  const browser = await chromium.launch({
    executablePath: process.env.PLAYWRIGHT_EXECUTABLE_PATH,
    headless: true
  });
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    const site = pathToFileURL(path.join(__dirname, '..', 'index.html')).href;
    for (const width of [1440, 390, 320]) {
      await page.setViewportSize({ width, height: 900 });
      await page.goto(site);
      await page.locator('.brand img').evaluate(image => image.decode());
      assert.equal(await page.locator('#weekly').isVisible(), true);
      const toggle = page.getByRole('switch', { name:'深色模式' });
      const background = () => page.locator('body').evaluate(body => getComputedStyle(body).backgroundColor);
      assert.equal(await background(), 'rgb(243, 239, 231)');
      await toggle.focus();
      await page.keyboard.press('Space');
      assert.equal(await toggle.getAttribute('aria-checked'), 'true');
      assert.equal(await background(), 'rgb(11, 11, 12)');
      await page.reload();
      assert.equal(await toggle.getAttribute('aria-checked'), 'true');
      await page.locator('.sections a[href="#stories"]').click();
      assert.equal(await background(), 'rgb(11, 11, 12)');
      await toggle.click();
      assert.equal(await page.locator('#stories').isVisible(), true);
      await page.reload();
      assert.equal(await background(), 'rgb(243, 239, 231)');
      await page.locator('.sections a[href="#weekly"]').click();
      if (width === 1440 && process.env.PREVIEW_OUTPUT) {
        await page.screenshot({ path: process.env.PREVIEW_OUTPUT });
      }
      for (const id of ['tools', 'stories', 'trends', 'weekly']) {
        await page.locator('.sections a[href="#' + id + '"]').click();
        await page.locator('#' + id).waitFor({ state: 'visible' });
        assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
      }
      await page.getByText('讀本期週報', {exact:true}).click();
      await page.locator('#issue-001').waitFor({ state:'visible' });
      assert.equal(await page.locator('.sections [aria-current]').textContent(),'本週週報');
      await page.locator('a.subscribe').click();
      await page.waitForFunction(() => document.querySelector('#newsletter').open);
      await page.locator('.sections a[href="#tools"]').click();
      const select = page.locator('#category');
      for (const value of await select.locator('option').evaluateAll(options => options.map(item => item.value))) {
        await select.selectOption(value);
        assert.equal(await page.locator('[data-category]:visible').count(), value === 'all' ? 3 : 1);
      }
      await page.goto(site + '#operator');
      assert.equal(await page.locator('#stories').isVisible(), true);
      const missing = await page.locator('a[href^="#"]').evaluateAll(links => links.filter(link => !document.getElementById(link.hash.slice(1))).map(link => link.hash));
      assert.deepEqual(missing, []);
      console.log(width, 'px navigation, reading view, filters, anchors and layout passed.');
    }
    await page.goto(pathToFileURL(path.join(__dirname, 'dujiaoren-launch-report.html')).href);
    assert.equal(await page.locator('main section').count(),8);
    await page.getByText('Open the website mockup').click();
    assert.equal(await page.locator('#weekly').isVisible(),true);
    assert.deepEqual(errors,[]);
  } finally {
    await browser.close();
  }
})().catch(error => {console.error(error.message);process.exitCode=1;});
