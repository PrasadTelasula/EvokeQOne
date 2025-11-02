import { createContext, useContext, useEffect, useState } from 'react'

export type ThemeColor = 'blue' | 'purple' | 'teal' | 'emerald' | 'rose' | 'orange'

type ThemeColorContextType = {
  themeColor: ThemeColor
  setThemeColor: (color: ThemeColor) => void
}

const ThemeColorContext = createContext<ThemeColorContextType | undefined>(undefined)

export const themeColors = {
  blue: {
    name: 'Blue',
    light: '221.2 83.2% 53.3%',
    dark: '217.2 91.2% 59.8%',
    preview: 'hsl(221.2, 83.2%, 53.3%)',
  },
  purple: {
    name: 'Purple',
    light: '262 83% 58%',
    dark: '263 70% 65%',
    preview: 'hsl(262, 83%, 58%)',
  },
  teal: {
    name: 'Teal',
    light: '173 80% 40%',
    dark: '173 75% 50%',
    preview: 'hsl(173, 80%, 40%)',
  },
  emerald: {
    name: 'Emerald',
    light: '160 84% 39%',
    dark: '160 84% 45%',
    preview: 'hsl(160, 84%, 39%)',
  },
  rose: {
    name: 'Rose',
    light: '346 77% 50%',
    dark: '346 77% 60%',
    preview: 'hsl(346, 77%, 50%)',
  },
  orange: {
    name: 'Orange',
    light: '24 95% 53%',
    dark: '24 95% 58%',
    preview: 'hsl(24, 95%, 53%)',
  },
}

export function ThemeColorProvider({ children }: { children: React.ReactNode }) {
  const [themeColor, setThemeColorState] = useState<ThemeColor>(() => {
    const stored = localStorage.getItem('theme-color')
    return (stored as ThemeColor) || 'blue'
  })

  const setThemeColor = (color: ThemeColor) => {
    setThemeColorState(color)
    localStorage.setItem('theme-color', color)
  }

  useEffect(() => {
    const root = document.documentElement
    const theme = themeColors[themeColor]

    // Update CSS variables for light mode
    root.style.setProperty('--primary-light', theme.light)

    // Update CSS variables for dark mode
    root.style.setProperty('--primary-dark', theme.dark)

    // Apply immediately based on current theme
    const isDark = root.classList.contains('dark')
    root.style.setProperty('--primary', isDark ? theme.dark : theme.light)
  }, [themeColor])

  return (
    <ThemeColorContext.Provider value={{ themeColor, setThemeColor }}>
      {children}
    </ThemeColorContext.Provider>
  )
}

export function useThemeColor() {
  const context = useContext(ThemeColorContext)
  if (context === undefined) {
    throw new Error('useThemeColor must be used within a ThemeColorProvider')
  }
  return context
}
