/**
 * Public Layout Component - Wrapper with Header and Footer
 */
import { type FC, ReactNode } from 'react'
import { useTheme } from 'next-themes'
import { Header } from './Header'
import { Footer } from './Footer'
import Threads from '@/components/Threads'

interface PublicLayoutProps {
  children: ReactNode
}

export const PublicLayout: FC<PublicLayoutProps> = ({ children }) => {
  const { resolvedTheme } = useTheme()

  // Use white for dark theme, darker color for light theme
  const threadsColor: [number, number, number] =
    resolvedTheme === 'dark' ? [1, 1, 1] : [0.3, 0.3, 0.3]

  // Full opacity for dark mode to make lines highly visible
  const opacity = resolvedTheme === 'dark' ? 'opacity-100' : 'opacity-30'

  return (
    <div className="min-h-screen flex flex-col relative">
      {/* Animated background */}
      <div className={`fixed inset-0 z-[-1] w-full h-full ${opacity}`}>
        <Threads
          key={resolvedTheme}
          color={threadsColor}
          amplitude={2}
          distance={0.4}
          enableMouseInteraction={true}
        />
      </div>

      <Header />
      <main className="flex-1">{children}</main>
      <Footer />
    </div>
  )
}
