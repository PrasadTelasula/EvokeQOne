/**
 * NavigationDock Component - Apple-style floating dock navigation
 */
import { type FC } from 'react'
import { Home as HomeIcon, Users, Bell, Wrench, BookOpen, SunMoon } from 'lucide-react'
import { useTheme } from 'next-themes'
import { Dock, DockItem, DockLabel, DockIcon } from '@/components/motion-primitives/dock'

interface NavigationDockProps {
  className?: string
}

export const NavigationDock: FC<NavigationDockProps> = ({ className }) => {
  const { setTheme, theme } = useTheme()

  const navItems = [
    { label: 'Home', href: '#home', icon: HomeIcon },
    { label: 'Team', href: '#team', icon: Users },
    { label: 'Updates', href: '#updates', icon: Bell },
    { label: 'Tools', href: '#tools', icon: Wrench },
    { label: 'Resources', href: '#resources', icon: BookOpen },
  ]

  const scrollToSection = (href: string) => {
    const id = href.replace('#', '')
    const element = document.getElementById(id)
    if (element) {
      element.scrollIntoView({ behavior: 'smooth', block: 'start' })
    }
  }

  const toggleTheme = () => {
    setTheme(theme === 'dark' ? 'light' : 'dark')
  }

  return (
    <div className={className}>
      <Dock className="items-end pb-3">
        {navItems.map((item, idx) => {
          const Icon = item.icon
          return (
            <DockItem
              key={idx}
              onClick={() => scrollToSection(item.href)}
              className="aspect-square rounded-full bg-gray-200 dark:bg-neutral-800"
            >
              <DockLabel>{item.label}</DockLabel>
              <DockIcon>
                <Icon className="h-full w-full text-neutral-600 dark:text-neutral-300" />
              </DockIcon>
            </DockItem>
          )
        })}
        {/* Theme Toggle */}
        <DockItem
          onClick={toggleTheme}
          className="aspect-square rounded-full bg-gray-200 dark:bg-neutral-800"
        >
          <DockLabel>Theme</DockLabel>
          <DockIcon>
            <SunMoon className="h-full w-full text-neutral-600 dark:text-neutral-300" />
          </DockIcon>
        </DockItem>
      </Dock>
    </div>
  )
}
