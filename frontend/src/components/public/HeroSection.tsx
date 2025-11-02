/**
 * Hero Section Component - Landing page hero banner
 */
import { type FC } from 'react'
import { ArrowRight, ChevronDown } from 'lucide-react'

export const HeroSection: FC = () => {
  const scrollToTeam = () => {
    const element = document.getElementById('team')
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' })
    }
  }

  return (
    <section
      id="home"
      className="relative min-h-[90vh] flex items-center justify-center bg-gradient-to-br from-primary/10 via-background to-secondary/10"
    >
      <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <div className="max-w-4xl mx-auto text-center">
          {/* Main Heading */}
          <h1 className="text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-bold tracking-tight mb-6">
            <span className="bg-clip-text text-transparent bg-gradient-to-r from-primary to-secondary">
              Quality Assurance
            </span>
            <br />
            Excellence Starts Here
          </h1>

          {/* Subheading */}
          <p className="text-lg sm:text-xl md:text-2xl text-muted-foreground mb-8 max-w-2xl mx-auto">
            Empowering teams with cutting-edge tools, comprehensive resources, and collaborative innovation in software quality assurance.
          </p>

          {/* CTA Buttons */}
          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center mb-12">
            <button
              onClick={scrollToTeam}
              className="inline-flex items-center justify-center px-6 py-3 bg-primary text-primary-foreground rounded-md text-lg font-medium hover:bg-primary/90 focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2 transition-all shadow-lg hover:shadow-xl"
            >
              Meet Our Team
              <ArrowRight className="ml-2 w-5 h-5" aria-hidden="true" />
            </button>
            <a
              href="#tools"
              onClick={(e) => {
                e.preventDefault()
                const element = document.getElementById('tools')
                if (element) element.scrollIntoView({ behavior: 'smooth' })
              }}
              className="inline-flex items-center justify-center px-6 py-3 border-2 border-primary text-primary rounded-md text-lg font-medium hover:bg-primary hover:text-primary-foreground focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2 transition-all"
            >
              Explore Tools
            </a>
          </div>

          {/* Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6 max-w-3xl mx-auto">
            <div className="p-4 bg-card rounded-lg shadow-md border">
              <div className="text-3xl font-bold text-primary mb-1">15+</div>
              <div className="text-sm text-muted-foreground">Team Members</div>
            </div>
            <div className="p-4 bg-card rounded-lg shadow-md border">
              <div className="text-3xl font-bold text-primary mb-1">50+</div>
              <div className="text-sm text-muted-foreground">QA Tools</div>
            </div>
            <div className="p-4 bg-card rounded-lg shadow-md border">
              <div className="text-3xl font-bold text-primary mb-1">100+</div>
              <div className="text-sm text-muted-foreground">Resources</div>
            </div>
            <div className="p-4 bg-card rounded-lg shadow-md border">
              <div className="text-3xl font-bold text-primary mb-1">24/7</div>
              <div className="text-sm text-muted-foreground">Support</div>
            </div>
          </div>
        </div>
      </div>

      {/* Scroll Indicator */}
      <div className="absolute bottom-8 left-1/2 -translate-x-1/2 animate-bounce">
        <ChevronDown className="w-8 h-8 text-muted-foreground" aria-hidden="true" />
      </div>
    </section>
  )
}
