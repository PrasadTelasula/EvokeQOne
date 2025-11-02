const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: false });
  const context = await browser.newContext();
  const page = await context.newPage();

  // Enable console logging
  page.on('console', msg => console.log('BROWSER CONSOLE:', msg.text()));

  // Enable network logging
  page.on('request', request => {
    if (request.url().includes('login')) {
      console.log('REQUEST:', request.method(), request.url());
    }
  });

  page.on('response', async response => {
    if (response.url().includes('login')) {
      console.log('RESPONSE:', response.status(), response.url());
      try {
        const body = await response.text();
        console.log('RESPONSE BODY:', body);
      } catch (e) {
        console.log('Could not read response body');
      }
    }
  });

  try {
    console.log('\n=== Step 1: Navigate to homepage ===');
    await page.goto('http://localhost:5174');
    await page.waitForLoadState('networkidle');
    console.log('Current URL:', page.url());
    await page.screenshot({ path: 'step1-homepage.png' });

    console.log('\n=== Step 2: Click Admin Login button ===');
    const loginButton = await page.locator('text=Admin Login').first();
    await loginButton.click();
    await page.waitForLoadState('networkidle');
    console.log('Current URL after click:', page.url());
    await page.screenshot({ path: 'step2-after-login-click.png' });

    console.log('\n=== Step 3: Fill in login form ===');
    await page.fill('input[type="email"]', 'admin@evoketech.com');
    await page.fill('input[type="password"]', 'admin123');
    await page.screenshot({ path: 'step3-form-filled.png' });

    console.log('\n=== Step 4: Submit login form ===');
    await page.click('button[type="submit"]');

    // Wait for navigation or error
    await page.waitForTimeout(3000);
    console.log('Current URL after submit:', page.url());
    await page.screenshot({ path: 'step4-after-submit.png' });

    // Check for error messages
    const errorElement = await page.locator('[role="alert"]').first();
    if (await errorElement.isVisible()) {
      const errorText = await errorElement.textContent();
      console.log('ERROR MESSAGE:', errorText);
    }

    console.log('\n=== Test completed ===');
  } catch (error) {
    console.error('ERROR:', error.message);
    await page.screenshot({ path: 'error-screenshot.png' });
  } finally {
    await page.waitForTimeout(2000);
    await browser.close();
  }
})();
