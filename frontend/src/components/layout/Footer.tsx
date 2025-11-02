/**
 * Footer Component - Footer with company info and links
 */
import { type FC } from 'react'
import { Github, Linkedin, Twitter, Mail } from 'lucide-react'
import { cn } from '@/lib/utils'

interface FooterProps {
  className?: string
}

export const Footer: FC<FooterProps> = ({ className }) => {
  const currentYear = new Date().getFullYear()

  const socialLinks = [
    { icon: Github, href: 'https://github.com/evoke', label: 'GitHub' },
    { icon: Linkedin, href: 'https://linkedin.com/company/evoke', label: 'LinkedIn' },
    { icon: Twitter, href: 'https://twitter.com/evoke', label: 'Twitter' },
    { icon: Mail, href: 'mailto:qa-team@evoke.com', label: 'Email' },
  ]

  const footerLinks = [
    { label: 'About Us', href: '#' },
    { label: 'Contact', href: '#' },
    { label: 'Privacy Policy', href: '#' },
    { label: 'Terms of Service', href: '#' },
  ]

  return (
    <footer className={cn('border-t bg-background', className)}>
      <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {/* Brand Section */}
          <div className="space-y-4">
            <div className="flex items-center space-x-2">
              <div className="w-8 h-8 bg-primary rounded-md flex items-center justify-center">
                <span className="text-primary-foreground font-bold text-lg">Q1</span>
              </div>
              <span className="font-bold text-xl">Evoke Q One</span>
            </div>
            <p className="text-sm text-muted-foreground">
              Empowering quality assurance excellence through innovative tools, resources, and collaboration.
            </p>
          </div>

          {/* Links Section */}
          <div className="space-y-4">
            <h3 className="font-semibold text-lg">Quick Links</h3>
            <nav className="flex flex-col space-y-2" aria-label="Footer navigation">
              {footerLinks.map((link) => (
                <a
                  key={link.label}
                  href={link.href}
                  className="text-sm text-muted-foreground hover:text-foreground transition-colors focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2 rounded-sm"
                >
                  {link.label}
                </a>
              ))}
            </nav>
          </div>

          {/* Social Links Section */}
          <div className="space-y-4">
            <h3 className="font-semibold text-lg">Connect With Us</h3>
            <div className="flex space-x-4">
              {socialLinks.map((social) => (
                <a
                  key={social.label}
                  href={social.href}
                  className="text-muted-foreground hover:text-foreground transition-colors focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2 rounded-sm"
                  aria-label={social.label}
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  <social.icon className="w-5 h-5" aria-hidden="true" />
                </a>
              ))}
            </div>
          </div>
        </div>

        {/* Copyright */}
        <div className="mt-8 pt-8 border-t">
          <p className="text-sm text-center text-muted-foreground">
            &copy; {currentYear} Evoke Technologies. All rights reserved.
          </p>
        </div>
      </div>
    </footer>
  )
}
