/**
 * Header Component - Navigation header with logo and dock menu
 */
import { type FC, useState } from 'react'
import { Menu, X } from 'lucide-react'
import { cn } from '@/lib/utils'
import { NavigationDock } from './NavigationDock'
import { ModeToggle } from '@/components/ui/mode-toggle'
import { ThemeSelector } from '@/components/ui/theme-selector'

interface HeaderProps {
  className?: string
}

export const Header: FC<HeaderProps> = ({ className }) => {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false)

  const navItems = [
    { label: 'Home', href: '#home' },
    { label: 'Team', href: '#team' },
    { label: 'Updates', href: '#updates' },
    { label: 'Tools', href: '#tools' },
    { label: 'Resources', href: '#resources' },
  ]

  const scrollToSection = (href: string) => {
    const id = href.replace('#', '')
    const element = document.getElementById(id)
    if (element) {
      element.scrollIntoView({ behavior: 'smooth', block: 'start' })
      setMobileMenuOpen(false)
    }
  }

  return (
    <header
      className={cn(
        'sticky top-0 z-50 w-full border-b bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60',
        className
      )}
    >
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex h-16 items-center justify-between">
          {/* Logo */}
          <div className="flex items-center">
            <a href="#home" className="flex items-center gap-3" onClick={(e) => {
              e.preventDefault()
              scrollToSection('#home')
            }}>
              <div className="w-8 h-8 bg-primary rounded-md flex items-center justify-center flex-shrink-0">
                <span className="text-primary-foreground font-bold text-lg">Q1</span>
              </div>
              <span className="font-bold text-xl">Evoke Q One</span>
            </a>
          </div>

          {/* Desktop Navigation with Dock */}
          <div className="hidden md:flex items-center">
            <NavigationDock />
          </div>

          {/* Theme Controls & Admin Login Button */}
          <div className="hidden md:flex items-center gap-2">
            <ModeToggle />
            <ThemeSelector />
            <div className="h-6 w-px bg-border mx-1" />
            <a
              href="/login"
              className="inline-flex items-center justify-center rounded-md bg-primary px-4 py-2 text-sm font-medium text-primary-foreground shadow hover:bg-primary/90 focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2 transition-colors"
            >
              Admin Login
            </a>
          </div>

          {/* Mobile Menu Button */}
          <button
            type="button"
            className="md:hidden inline-flex items-center justify-center rounded-md p-2 text-foreground hover:bg-accent focus:outline-none focus:ring-2 focus:ring-inset focus:ring-primary"
            onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
            aria-expanded={mobileMenuOpen}
            aria-label="Toggle menu"
          >
            {mobileMenuOpen ? (
              <X className="h-6 w-6" aria-hidden="true" />
            ) : (
              <Menu className="h-6 w-6" aria-hidden="true" />
            )}
          </button>
        </div>
      </div>

      {/* Mobile Menu */}
      {mobileMenuOpen && (
        <div className="md:hidden border-t">
          <nav className="px-4 py-4 space-y-1" aria-label="Mobile navigation">
            {navItems.map((item) => (
              <a
                key={item.href}
                href={item.href}
                onClick={(e) => {
                  e.preventDefault()
                  scrollToSection(item.href)
                }}
                className="block px-3 py-2 rounded-md text-base font-medium text-foreground/80 hover:text-foreground hover:bg-accent focus:outline-none focus:ring-2 focus:ring-primary transition-colors"
              >
                {item.label}
              </a>
            ))}
            <a
              href="/login"
              className="block px-3 py-2 mt-4 rounded-md text-center bg-primary text-primary-foreground font-medium hover:bg-primary/90 focus:outline-none focus:ring-2 focus:ring-primary transition-colors"
            >
              Admin Login
            </a>
          </nav>
        </div>
      )}
    </header>
  )
}
