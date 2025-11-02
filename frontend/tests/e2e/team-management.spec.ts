/**
 * E2E tests for team member management
 */
import { test, expect } from '@playwright/test'

test.describe('Team Member Management', () => {
  test.beforeEach(async ({ page }) => {
    // Login as admin
    await page.goto('/admin/login')
    await page.getByLabel(/email/i).fill('admin@evoketech.com')
    await page.getByLabel(/password/i).fill('AdminPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    await expect(page).toHaveURL(/\/admin\/dashboard/, { timeout: 10000 })

    // Navigate to team members page
    await page.goto('/admin/team-members')
  })

  test('should display team members list', async ({ page }) => {
    await expect(
      page.getByRole('heading', { name: /team members/i })
    ).toBeVisible()

    // Should have a table or list
    await expect(page.getByRole('table')).toBeVisible()
  })

  test('should open create team member dialog', async ({ page }) => {
    await page.getByRole('button', { name: /add team member/i }).click()

    // Dialog should be visible
    await expect(page.getByRole('dialog')).toBeVisible()
    await expect(page.getByLabel(/full name/i)).toBeVisible()
    await expect(page.getByLabel(/role/i)).toBeVisible()
  })

  test('should create a new team member', async ({ page }) => {
    await page.getByRole('button', { name: /add team member/i }).click()

    // Fill form
    await page.getByLabel(/full name/i).fill('Test User')
    await page.getByLabel(/role/i).fill('QA Engineer')
    await page.getByLabel(/email/i).fill('test@evoketech.com')
    await page
      .getByLabel(/bio/i)
      .fill('Senior QA Engineer with 5 years experience')

    // Submit
    await page.getByRole('button', { name: /create|save/i }).click()

    // Should show success message
    await expect(page.getByText(/success|created/i)).toBeVisible({
      timeout: 5000,
    })

    // Should see new member in list
    await expect(page.getByText('Test User')).toBeVisible()
  })

  test('should show validation errors for invalid data', async ({ page }) => {
    await page.getByRole('button', { name: /add team member/i }).click()

    // Try to submit without required fields
    await page.getByRole('button', { name: /create|save/i }).click()

    // Should show validation errors
    await expect(page.getByText(/required/i).first()).toBeVisible()
  })

  test('should edit a team member', async ({ page }) => {
    // Click edit on first team member
    await page.getByRole('button', { name: /edit/i }).first().click()

    // Dialog should open with existing data
    await expect(page.getByRole('dialog')).toBeVisible()

    // Update name
    const nameInput = page.getByLabel(/full name/i)
    await nameInput.clear()
    await nameInput.fill('Updated Name')

    // Save
    await page.getByRole('button', { name: /update|save/i }).click()

    // Should show success
    await expect(page.getByText(/success|updated/i)).toBeVisible({
      timeout: 5000,
    })

    // Should see updated name
    await expect(page.getByText('Updated Name')).toBeVisible()
  })

  test('should delete a team member', async ({ page }) => {
    // Click delete on first team member
    await page.getByRole('button', { name: /delete/i }).first().click()

    // Confirm deletion
    await expect(page.getByText(/confirm|are you sure/i)).toBeVisible()
    await page.getByRole('button', { name: /confirm|yes/i }).click()

    // Should show success
    await expect(page.getByText(/success|deleted/i)).toBeVisible({
      timeout: 5000,
    })
  })

  test('should filter team members', async ({ page }) => {
    // If there's a search/filter input
    const searchInput = page.getByPlaceholder(/search/i)
    if (await searchInput.isVisible()) {
      await searchInput.fill('QA Engineer')

      // Results should be filtered
      await page.waitForTimeout(500)
      const rows = page.getByRole('row')
      await expect(rows).not.toHaveCount(0)
    }
  })

  test('should paginate team members', async ({ page }) => {
    // If there's pagination
    const nextButton = page.getByRole('button', { name: /next/i })
    if (await nextButton.isVisible()) {
      await nextButton.click()

      // Should load next page
      await page.waitForTimeout(500)
    }
  })
})
