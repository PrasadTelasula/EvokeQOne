/**
 * E2E tests for authentication flow
 */
import { test, expect } from '@playwright/test'

test.describe('Authentication', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/admin/login')
  })

  test('should display login form', async ({ page }) => {
    await expect(page.getByRole('heading', { name: /admin login/i })).toBeVisible()
    await expect(page.getByLabel(/email/i)).toBeVisible()
    await expect(page.getByLabel(/password/i)).toBeVisible()
    await expect(page.getByRole('button', { name: /sign in/i })).toBeVisible()
  })

  test('should show validation errors for empty fields', async ({ page }) => {
    await page.getByRole('button', { name: /sign in/i }).click()

    await expect(page.getByText(/email is required/i)).toBeVisible()
    await expect(page.getByText(/password is required/i)).toBeVisible()
  })

  test('should show error for invalid email format', async ({ page }) => {
    await page.getByLabel(/email/i).fill('invalid-email')
    await page.getByLabel(/password/i).fill('Password123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    await expect(page.getByText(/invalid email/i)).toBeVisible()
  })

  test('should show error for incorrect credentials', async ({ page }) => {
    await page.getByLabel(/email/i).fill('admin@evoketech.com')
    await page.getByLabel(/password/i).fill('WrongPassword!')
    await page.getByRole('button', { name: /sign in/i }).click()

    // Wait for API response
    await page.waitForTimeout(1000)

    // Should show error message
    await expect(
      page.getByText(/incorrect email or password/i)
    ).toBeVisible({ timeout: 5000 })
  })

  test('should successfully login with valid credentials', async ({ page }) => {
    await page.getByLabel(/email/i).fill('admin@evoketech.com')
    await page.getByLabel(/password/i).fill('AdminPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    // Should redirect to dashboard
    await expect(page).toHaveURL(/\/admin\/dashboard/, { timeout: 10000 })
    await expect(page.getByRole('heading', { name: /dashboard/i })).toBeVisible()
  })

  test('should logout successfully', async ({ page }) => {
    // Login first
    await page.getByLabel(/email/i).fill('admin@evoketech.com')
    await page.getByLabel(/password/i).fill('AdminPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    await expect(page).toHaveURL(/\/admin\/dashboard/, { timeout: 10000 })

    // Logout
    await page.getByRole('button', { name: /logout/i }).click()

    // Should redirect to login
    await expect(page).toHaveURL(/\/admin\/login/, { timeout: 5000 })
  })

  test('should persist session on page reload', async ({ page }) => {
    // Login
    await page.getByLabel(/email/i).fill('admin@evoketech.com')
    await page.getByLabel(/password/i).fill('AdminPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    await expect(page).toHaveURL(/\/admin\/dashboard/, { timeout: 10000 })

    // Reload page
    await page.reload()

    // Should still be on dashboard
    await expect(page.getByRole('heading', { name: /dashboard/i })).toBeVisible()
  })

  test('should redirect to login when accessing protected route without auth', async ({
    page,
  }) => {
    await page.goto('/admin/dashboard')

    // Should redirect to login
    await expect(page).toHaveURL(/\/admin\/login/, { timeout: 5000 })
  })
})
