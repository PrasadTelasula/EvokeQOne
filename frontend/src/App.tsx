import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider } from '@/contexts/AuthContext'
import { ThemeProvider } from '@/components/theme-provider'
import { ThemeColorProvider } from '@/contexts/ThemeColorContext'
import { ProtectedRoute } from '@/routes/ProtectedRoute'
import { HomePage } from '@/pages/HomePage'
import { AdminLoginPage } from '@/pages/AdminLoginPage'
import { AdminDashboard } from '@/pages/AdminDashboard'

function App() {
  return (
    <ThemeProvider attribute="class" defaultTheme="system" enableSystem>
      <ThemeColorProvider>
        <BrowserRouter>
          <AuthProvider>
            <Routes>
              {/* Public Routes */}
              <Route path="/" element={<HomePage />} />
              <Route path="/login" element={<AdminLoginPage />} />

              {/* Admin Routes - Protected */}
              <Route
                path="/admin/dashboard"
                element={
                  <ProtectedRoute>
                    <AdminDashboard />
                  </ProtectedRoute>
                }
              />

              {/* Redirect /admin to /admin/dashboard */}
              <Route path="/admin" element={<Navigate to="/admin/dashboard" replace />} />

              {/* Catch all - redirect to home */}
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
          </AuthProvider>
        </BrowserRouter>
      </ThemeColorProvider>
    </ThemeProvider>
  )
}

export default App
