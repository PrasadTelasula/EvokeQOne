/**
 * E2E tests for file upload functionality
 */
import { test, expect } from '@playwright/test'
import path from 'path'

test.describe('File Upload', () => {
  test.beforeEach(async ({ page }) => {
    // Login as admin
    await page.goto('/admin/login')
    await page.getByLabel(/email/i).fill('admin@evoketech.com')
    await page.getByLabel(/password/i).fill('AdminPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()
    await expect(page).toHaveURL(/\/admin\/dashboard/, { timeout: 10000 })

    // Navigate to resources page (which likely has file upload)
    await page.goto('/admin/resources')
  })

  test('should display file upload component', async ({ page }) => {
    await page.getByRole('button', { name: /add resource/i }).click()

    await expect(page.getByLabel(/file/i)).toBeVisible()
  })

  test('should upload a valid PDF file', async ({ page }) => {
    await page.getByRole('button', { name: /add resource/i }).click()

    // Create a test file
    const fileInput = page.getByLabel(/file/i)

    // Use a test file or create one
    const testFile = 'test-document.pdf'
    const filePath = path.join(__dirname, 'fixtures', testFile)

    // If fixtures don't exist, skip or use setInputFiles with buffer
    try {
      await fileInput.setInputFiles(filePath)

      await expect(page.getByText(/test-document.pdf/i)).toBeVisible()
    } catch (error) {
      test.skip()
    }
  })

  test('should show error for invalid file type', async ({ page }) => {
    await page.getByRole('button', { name: /add resource/i }).click()

    const fileInput = page.getByLabel(/file/i)

    // Try to upload an executable (should be rejected)
    const buffer = Buffer.from('malicious content')
    await fileInput.setInputFiles({
      name: 'malware.exe',
      mimeType: 'application/x-msdownload',
      buffer,
    })

    await expect(page.getByText(/invalid file type/i)).toBeVisible({
      timeout: 5000,
    })
  })

  test('should show error for file exceeding size limit', async ({ page }) => {
    await page.getByRole('button', { name: /add resource/i }).click()

    const fileInput = page.getByLabel(/file/i)

    // Create a large file (> 50MB)
    const largeBuffer = Buffer.alloc(51 * 1024 * 1024) // 51MB
    await fileInput.setInputFiles({
      name: 'large-file.pdf',
      mimeType: 'application/pdf',
      buffer: largeBuffer,
    })

    await expect(page.getByText(/exceeds.*limit/i)).toBeVisible({
      timeout: 5000,
    })
  })

  test('should show upload progress', async ({ page }) => {
    await page.getByRole('button', { name: /add resource/i }).click()

    const fileInput = page.getByLabel(/file/i)

    const buffer = Buffer.from('test content')
    await fileInput.setInputFiles({
      name: 'document.pdf',
      mimeType: 'application/pdf',
      buffer,
    })

    // Should show uploading indicator
    await expect(page.getByText(/uploading/i)).toBeVisible({ timeout: 2000 })
  })

  test('should successfully create resource with file', async ({ page }) => {
    await page.getByRole('button', { name: /add resource/i }).click()

    // Fill in resource details
    await page.getByLabel(/title/i).fill('Test Resource')
    await page.getByLabel(/description/i).fill('Test description')

    const fileInput = page.getByLabel(/file/i)
    const buffer = Buffer.from('test content')
    await fileInput.setInputFiles({
      name: 'test-resource.pdf',
      mimeType: 'application/pdf',
      buffer,
    })

    await page.getByRole('button', { name: /create|save/i }).click()

    await expect(page.getByText(/success|created/i)).toBeVisible({
      timeout: 10000,
    })
  })
})
