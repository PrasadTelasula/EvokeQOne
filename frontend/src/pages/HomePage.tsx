/**
 * HomePage Component - Main landing page
 * Composes all sections: Hero, Team, Updates, Tools, Resources
 */
import { type FC } from 'react'
import { PublicLayout } from '@/components/layout/PublicLayout'
import { HeroSection } from '@/components/public/HeroSection'
import { TeamSection } from '@/components/public/TeamSection'
import { UpdatesSection } from '@/components/public/UpdatesSection'
import { ToolsSection } from '@/components/public/ToolsSection'
import { ResourcesSection } from '@/components/public/ResourcesSection'

export const HomePage: FC = () => {
  return (
    <PublicLayout>
      <HeroSection />
      <TeamSection />
      <UpdatesSection />
      <ToolsSection />
      <ResourcesSection />
    </PublicLayout>
  )
}
