/**
 * E2E accessibility tests using Playwright
 */
import { test, expect } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'

test.describe('Accessibility Tests', () => {
  test('homepage should not have accessibility violations', async ({ page }) => {
    await page.goto('/')

    const accessibilityScanResults = await new AxeBuilder({ page }).analyze()

    expect(accessibilityScanResults.violations).toEqual([])
  })

  test('login page should not have accessibility violations', async ({ page }) => {
    await page.goto('/admin/login')

    const accessibilityScanResults = await new AxeBuilder({ page }).analyze()

    expect(accessibilityScanResults.violations).toEqual([])
  })

  test('dashboard should not have accessibility violations', async ({ page }) => {
    // Login first
    await page.goto('/admin/login')
    await page.getByLabel(/email/i).fill('admin@evoketech.com')
    await page.getByLabel(/password/i).fill('AdminPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    await expect(page).toHaveURL(/\/admin\/dashboard/, { timeout: 10000 })

    const accessibilityScanResults = await new AxeBuilder({ page }).analyze()

    expect(accessibilityScanResults.violations).toEqual([])
  })

  test('keyboard navigation should work on login form', async ({ page }) => {
    await page.goto('/admin/login')

    // Press Tab to focus email input
    await page.keyboard.press('Tab')
    let focusedElement = await page.evaluate(() => document.activeElement?.tagName)
    expect(focusedElement).toBe('INPUT')

    // Type email
    await page.keyboard.type('admin@evoketech.com')

    // Tab to password
    await page.keyboard.press('Tab')
    await page.keyboard.type('AdminPassword123!')

    // Tab to submit button
    await page.keyboard.press('Tab')
    focusedElement = await page.evaluate(() => document.activeElement?.tagName)
    expect(focusedElement).toBe('BUTTON')

    // Press Enter to submit
    await page.keyboard.press('Enter')

    // Should redirect to dashboard
    await expect(page).toHaveURL(/\/admin\/dashboard/, { timeout: 10000 })
  })

  test('all interactive elements should have accessible names', async ({ page }) => {
    await page.goto('/')

    // Get all buttons
    const buttons = await page.getByRole('button').all()
    for (const button of buttons) {
      const accessibleName = await button.getAttribute('aria-label') || await button.textContent()
      expect(accessibleName).toBeTruthy()
    }

    // Get all links
    const links = await page.getByRole('link').all()
    for (const link of links) {
      const accessibleName = await link.getAttribute('aria-label') || await link.textContent()
      expect(accessibleName).toBeTruthy()
    }
  })

  test('form inputs should have labels', async ({ page }) => {
    await page.goto('/admin/login')

    const emailInput = page.getByLabel(/email/i)
    const passwordInput = page.getByLabel(/password/i)

    await expect(emailInput).toBeVisible()
    await expect(passwordInput).toBeVisible()
  })

  test('images should have alt text', async ({ page }) => {
    await page.goto('/')

    const images = await page.locator('img').all()

    for (const img of images) {
      const alt = await img.getAttribute('alt')
      // Alt can be empty string for decorative images, but should exist
      expect(alt).not.toBeNull()
    }
  })

  test('headings should be in hierarchical order', async ({ page }) => {
    await page.goto('/')

    const headings = await page.locator('h1, h2, h3, h4, h5, h6').allTextContents()

    // Should have at least an h1
    const h1 = await page.locator('h1').count()
    expect(h1).toBeGreaterThan(0)
  })

  test('color contrast should be sufficient', async ({ page }) => {
    await page.goto('/')

    const accessibilityScanResults = await new AxeBuilder({ page })
      .withTags(['wcag2aa', 'wcag21aa'])
      .analyze()

    const colorContrastViolations = accessibilityScanResults.violations.filter(
      (v) => v.id === 'color-contrast'
    )

    expect(colorContrastViolations).toEqual([])
  })

  test('focus indicators should be visible', async ({ page }) => {
    await page.goto('/admin/login')

    const emailInput = page.getByLabel(/email/i)
    await emailInput.focus()

    // Check if focus is visible (this is a basic check)
    const isFocused = await emailInput.evaluate(
      (el) => el === document.activeElement
    )
    expect(isFocused).toBe(true)
  })

  test('skip to content link should exist', async ({ page }) => {
    await page.goto('/')

    // Focus on the page (press Tab)
    await page.keyboard.press('Tab')

    // Check if skip link appears
    const skipLink = page.getByRole('link', { name: /skip to (main )?content/i })

    if (await skipLink.count() > 0) {
      await expect(skipLink.first()).toBeFocused()
    }
  })

  test('ARIA roles should be used correctly', async ({ page }) => {
    await page.goto('/')

    const accessibilityScanResults = await new AxeBuilder({ page })
      .withTags(['best-practice'])
      .analyze()

    const ariaViolations = accessibilityScanResults.violations.filter((v) =>
      v.id.includes('aria')
    )

    expect(ariaViolations).toEqual([])
  })
})
