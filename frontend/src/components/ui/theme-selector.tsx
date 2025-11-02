import { Palette, Check } from 'lucide-react'
import { useThemeColor, themeColors, type ThemeColor } from '@/contexts/ThemeColorContext'
import { useState, useRef, useEffect } from 'react'
import { cn } from '@/lib/utils'

export function ThemeSelector() {
  const { themeColor, setThemeColor } = useThemeColor()
  const [isOpen, setIsOpen] = useState(false)
  const dropdownRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    function handleClickOutside(event: MouseEvent) {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target as Node)) {
        setIsOpen(false)
      }
    }

    if (isOpen) {
      document.addEventListener('mousedown', handleClickOutside)
      return () => document.removeEventListener('mousedown', handleClickOutside)
    }
  }, [isOpen])

  const handleColorSelect = (color: ThemeColor) => {
    setThemeColor(color)
    setIsOpen(false)
  }

  return (
    <div className="relative" ref={dropdownRef}>
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="relative inline-flex h-9 w-9 items-center justify-center rounded-md border border-input bg-background hover:bg-accent hover:text-accent-foreground transition-colors"
        aria-label="Select theme color"
      >
        <Palette className="h-[1.2rem] w-[1.2rem]" />
      </button>

      {isOpen && (
        <div className="absolute right-0 mt-2 w-48 rounded-lg border border-border bg-popover p-3 shadow-lg z-50">
          <p className="text-xs font-semibold text-muted-foreground mb-3 px-1">Choose Theme Color</p>
          <div className="grid grid-cols-3 gap-2">
            {(Object.keys(themeColors) as ThemeColor[]).map((color) => (
              <button
                key={color}
                onClick={() => handleColorSelect(color)}
                className={cn(
                  'relative flex flex-col items-center gap-1.5 rounded-md p-2 hover:bg-accent transition-colors',
                  themeColor === color && 'bg-accent'
                )}
                aria-label={`Select ${themeColors[color].name} theme`}
              >
                <div
                  className="h-8 w-8 rounded-full ring-2 ring-offset-2 ring-offset-background transition-all"
                  style={{
                    backgroundColor: themeColors[color].preview,
                    ringColor: themeColor === color ? themeColors[color].preview : 'transparent',
                  }}
                >
                  {themeColor === color && (
                    <div className="flex h-full w-full items-center justify-center">
                      <Check className="h-4 w-4 text-white drop-shadow" />
                    </div>
                  )}
                </div>
                <span className="text-xs font-medium">{themeColors[color].name}</span>
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}
