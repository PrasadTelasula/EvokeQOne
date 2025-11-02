/**
 * Tools Section Component - QA tools catalog with categories
 */
import { type FC, useState } from 'react'
import { TransitionPanel } from '@/components/ui/transition-panel'
import { Download, ExternalLink, Wrench, Zap, Shield, Lock, Bug, FileSearch, Fingerprint, Eye } from 'lucide-react'
import { cn } from '@/lib/utils'

type ToolCategory = 'automation' | 'performance' | 'security' | 'all'

// Dummy security tools data
const dummySecurityTools = [
  {
    id: '1',
    name: 'OWASP ZAP',
    category: 'security',
    version: '2.14.0',
    description: 'Open-source web application security scanner for finding vulnerabilities in web applications during development and testing.',
    download_url: 'https://www.zaproxy.org/download/',
    icon: Shield,
    features: [
      'Automated scanner for common vulnerabilities',
      'Passive and active scanning modes',
      'REST API for CI/CD integration',
      'Powerful fuzzing capabilities'
    ],
    use_cases: 'Penetration testing, security regression testing, and continuous security monitoring in DevSecOps pipelines.'
  },
  {
    id: '2',
    name: 'Burp Suite',
    category: 'security',
    version: 'Professional',
    description: 'Industry-leading toolkit for web application security testing with advanced scanning and manual testing capabilities.',
    download_url: 'https://portswigger.net/burp',
    icon: Bug,
    features: [
      'Intercepting proxy for traffic analysis',
      'Advanced scanning engine',
      'Intruder for automated attacks',
      'Extensive extension marketplace'
    ],
    use_cases: 'Comprehensive security testing, vulnerability discovery, and security research for web applications.'
  },
  {
    id: '3',
    name: 'SonarQube',
    category: 'security',
    version: '10.3',
    description: 'Continuous code quality and security analysis platform detecting bugs, vulnerabilities, and code smells in source code.',
    download_url: 'https://www.sonarsource.com/products/sonarqube/',
    icon: FileSearch,
    features: [
      'Static application security testing (SAST)',
      'Supports 30+ programming languages',
      'Integration with CI/CD pipelines',
      'Security hotspot detection'
    ],
    use_cases: 'Code quality gates, security vulnerability detection, and technical debt management in development workflows.'
  },
  {
    id: '4',
    name: 'Nmap',
    category: 'security',
    version: '7.94',
    description: 'Network exploration and security auditing tool for discovering hosts, services, and vulnerabilities in network infrastructure.',
    download_url: 'https://nmap.org/download.html',
    icon: Fingerprint,
    features: [
      'Host and port discovery',
      'Service and version detection',
      'OS fingerprinting',
      'NSE scripting engine for custom scans'
    ],
    use_cases: 'Network inventory, security auditing, vulnerability assessment, and network mapping for infrastructure testing.'
  },
  {
    id: '5',
    name: 'Metasploit',
    category: 'security',
    version: '6.3',
    description: 'Penetration testing framework for identifying, exploiting, and validating vulnerabilities in systems and applications.',
    download_url: 'https://www.metasploit.com/',
    icon: Lock,
    features: [
      '3000+ exploit modules',
      'Payload generation and delivery',
      'Post-exploitation capabilities',
      'Social engineering toolkit'
    ],
    use_cases: 'Penetration testing, exploit development, security research, and vulnerability validation in authorized environments.'
  },
  {
    id: '6',
    name: 'Snyk',
    category: 'security',
    version: 'Cloud',
    description: 'Developer-first security platform for finding and fixing vulnerabilities in open source dependencies and container images.',
    download_url: 'https://snyk.io/',
    icon: Eye,
    features: [
      'Dependency vulnerability scanning',
      'Container image scanning',
      'Infrastructure as Code (IaC) security',
      'License compliance checking'
    ],
    use_cases: 'Software composition analysis, container security, and supply chain security for modern application development.'
  }
]

export const ToolsSection: FC = () => {
  const [activeToolIndex, setActiveToolIndex] = useState(0)

  return (
    <section id="tools" className="py-20 bg-muted/50">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl md:text-5xl font-bold mb-4">
            QA{' '}
            <span className="bg-clip-text text-transparent bg-gradient-to-r from-primary to-secondary">
              Tools Catalog
            </span>
          </h2>
          <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
            Powerful security tools to streamline your quality assurance workflow.
          </p>
        </div>

        {/* Tools with TransitionPanel */}
        <div className="max-w-5xl mx-auto">
          {/* Tool Tabs */}
          <div className="mb-6 flex flex-wrap gap-2 justify-center">
            {dummySecurityTools.map((tool, index) => {
              const Icon = tool.icon
              return (
                <button
                  key={index}
                  onClick={() => setActiveToolIndex(index)}
                  className={cn(
                    'rounded-lg px-4 py-2 text-sm font-medium transition-all flex items-center gap-2',
                    activeToolIndex === index
                      ? 'bg-primary text-primary-foreground shadow-lg scale-105'
                      : 'bg-card text-muted-foreground hover:bg-accent border hover:border-primary/50'
                  )}
                >
                  <Icon className="w-4 h-4" />
                  {tool.name}
                </button>
              )
            })}
          </div>

          {/* Tool Details Panel */}
          <div className="overflow-hidden border border-zinc-200 dark:border-zinc-700 rounded-lg bg-card">
            <TransitionPanel
              activeIndex={activeToolIndex}
              transition={{ duration: 0.2, ease: 'easeInOut' }}
              variants={{
                enter: { opacity: 0, y: -50, filter: 'blur(4px)' },
                center: { opacity: 1, y: 0, filter: 'blur(0px)' },
                exit: { opacity: 0, y: 50, filter: 'blur(4px)' },
              }}
            >
              {dummySecurityTools.map((tool, index) => {
                const Icon = tool.icon
                return (
                  <div key={index} className="p-8">
                    {/* Tool Header */}
                    <div className="flex items-start justify-between mb-6">
                      <div className="flex items-center gap-4">
                        <div className="p-3 bg-primary/10 rounded-lg">
                          <Icon className="w-8 h-8 text-primary" />
                        </div>
                        <div>
                          <h3 className="text-2xl font-bold text-zinc-800 dark:text-zinc-100 mb-1">
                            {tool.name}
                          </h3>
                          <div className="flex items-center gap-2">
                            <span className="text-xs bg-muted px-2 py-1 rounded font-medium">
                              v{tool.version}
                            </span>
                            <span className="text-xs bg-primary/10 text-primary px-2 py-1 rounded font-semibold uppercase">
                              {tool.category}
                            </span>
                          </div>
                        </div>
                      </div>
                    </div>

                    {/* Tool Description */}
                    <div className="mb-6">
                      <h4 className="font-semibold text-sm text-zinc-700 dark:text-zinc-300 mb-2">
                        Description
                      </h4>
                      <p className="text-zinc-600 dark:text-zinc-400">
                        {tool.description}
                      </p>
                    </div>

                    {/* Key Features */}
                    <div className="mb-6">
                      <h4 className="font-semibold text-sm text-zinc-700 dark:text-zinc-300 mb-3">
                        Key Features
                      </h4>
                      <ul className="space-y-2">
                        {tool.features.map((feature, idx) => (
                          <li key={idx} className="flex items-start gap-2 text-zinc-600 dark:text-zinc-400">
                            <Shield className="w-4 h-4 text-primary mt-0.5 shrink-0" />
                            <span className="text-sm">{feature}</span>
                          </li>
                        ))}
                      </ul>
                    </div>

                    {/* Use Cases */}
                    <div className="mb-6">
                      <h4 className="font-semibold text-sm text-zinc-700 dark:text-zinc-300 mb-2">
                        Use Cases
                      </h4>
                      <p className="text-sm text-zinc-600 dark:text-zinc-400">
                        {tool.use_cases}
                      </p>
                    </div>

                    {/* Download Button */}
                    <a
                      href={tool.download_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className={cn(
                        'inline-flex items-center justify-center px-6 py-3',
                        'bg-primary text-primary-foreground rounded-lg text-sm font-semibold',
                        'hover:bg-primary/90 focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2',
                        'transition-all gap-2 shadow-lg hover:shadow-xl'
                      )}
                    >
                      <ExternalLink className="w-4 h-4" aria-hidden="true" />
                      Visit Official Website
                    </a>
                  </div>
                )
              })}
            </TransitionPanel>
          </div>
        </div>
      </div>
    </section>
  )
}
