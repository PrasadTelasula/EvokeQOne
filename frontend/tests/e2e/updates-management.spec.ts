/**
 * E2E tests for updates/announcements management
 */
import { test, expect } from '@playwright/test'

test.describe('Updates Management', () => {
  test.beforeEach(async ({ page }) => {
    // Login as admin
    await page.goto('/admin/login')
    await page.getByLabel(/email/i).fill('admin@evoketech.com')
    await page.getByLabel(/password/i).fill('AdminPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()
    await expect(page).toHaveURL(/\/admin\/dashboard/, { timeout: 10000 })

    // Navigate to updates page
    await page.goto('/admin/updates')
  })

  test('should display updates list', async ({ page }) => {
    await expect(page.getByRole('heading', { name: /updates/i })).toBeVisible()
    await expect(page.getByRole('table')).toBeVisible()
  })

  test('should create a new update', async ({ page }) => {
    await page.getByRole('button', { name: /add update/i }).click()

    await page.getByLabel(/title/i).fill('New Testing Framework Released')
    await page
      .getByLabel(/content/i)
      .fill('We are excited to announce the release of our new testing framework.')
    await page.getByLabel(/priority/i).selectOption('high')

    await page.getByRole('button', { name: /create|save/i }).click()

    await expect(page.getByText(/success|created/i)).toBeVisible({
      timeout: 5000,
    })
    await expect(page.getByText('New Testing Framework Released')).toBeVisible()
  })

  test('should edit an update', async ({ page }) => {
    await page.getByRole('button', { name: /edit/i }).first().click()

    const titleInput = page.getByLabel(/title/i)
    await titleInput.clear()
    await titleInput.fill('Updated Title')

    await page.getByRole('button', { name: /update|save/i }).click()

    await expect(page.getByText(/success|updated/i)).toBeVisible({
      timeout: 5000,
    })
  })

  test('should delete an update', async ({ page }) => {
    await page.getByRole('button', { name: /delete/i }).first().click()
    await page.getByRole('button', { name: /confirm|yes/i }).click()

    await expect(page.getByText(/success|deleted/i)).toBeVisible({
      timeout: 5000,
    })
  })

  test('should filter updates by priority', async ({ page }) => {
    const priorityFilter = page.getByLabel(/priority/i)
    if (await priorityFilter.isVisible()) {
      await priorityFilter.selectOption('high')
      await page.waitForTimeout(500)
    }
  })
})
