/**
 * Updates Section Component - Latest security announcements/updates
 */
import { type FC, useState, useCallback } from 'react'
import { InfiniteSlider } from '@/components/ui/infinite-slider'
import { Calendar, AlertCircle, Info, AlertTriangle, Shield, Plus } from 'lucide-react'
import { cn } from '@/lib/utils'
import {
  MorphingDialog,
  MorphingDialogTrigger,
  MorphingDialogContent,
  MorphingDialogTitle,
  MorphingDialogSubtitle,
  MorphingDialogClose,
  MorphingDialogDescription,
  MorphingDialogContainer,
} from '@/components/ui/morphing-dialog'

// Dummy security updates data
const dummySecurityUpdates = [
  {
    id: '1',
    title: 'Critical SQL Injection Vulnerability Fixed',
    summary: 'Identified and patched a critical SQL injection vulnerability in the user authentication module. All production systems have been updated.',
    description: 'Our security team discovered a critical SQL injection vulnerability in the user authentication module that could have allowed attackers to bypass authentication and access sensitive data. The vulnerability was present in the login endpoint where user input was not properly sanitized before being used in database queries. We immediately patched the vulnerability by implementing parameterized queries and input validation. All production systems have been updated and no evidence of exploitation was found in our logs.',
    priority: 'urgent',
    category: 'Security Patch',
    date: '2025-10-28',
    cve: 'CVE-2025-1234',
    impact: 'High - Authentication bypass possible',
    remediation: 'All systems patched. No user action required.'
  },
  {
    id: '2',
    title: 'New OWASP Top 10 Compliance Achieved',
    summary: 'Successfully completed comprehensive security audit and achieved 100% compliance with OWASP Top 10 2023 security standards.',
    description: 'After months of dedicated effort, our application has achieved 100% compliance with the OWASP Top 10 2023 security standards. This comprehensive audit covered all aspects of application security including injection flaws, broken authentication, sensitive data exposure, XML external entities, broken access control, security misconfiguration, cross-site scripting, insecure deserialization, using components with known vulnerabilities, and insufficient logging and monitoring. Our team implemented numerous security enhancements and best practices to meet these standards.',
    priority: 'high',
    category: 'Compliance',
    date: '2025-10-25',
    cve: null,
    impact: 'Medium - Improved overall security posture',
    remediation: 'Continuous monitoring and annual re-certification planned.'
  },
  {
    id: '3',
    title: 'XSS Prevention Update Deployed',
    summary: 'Enhanced content security policy (CSP) headers and implemented stricter input sanitization to prevent cross-site scripting attacks.',
    description: 'We have deployed comprehensive XSS prevention measures across our application. This includes implementing strict Content Security Policy (CSP) headers that prevent inline script execution, enhanced input sanitization using industry-standard libraries, output encoding for all user-generated content, and automatic escaping in our templating engine. These measures significantly reduce the risk of XSS attacks and protect our users from malicious scripts.',
    priority: 'high',
    category: 'Security Update',
    date: '2025-10-20',
    cve: 'CVE-2025-5678',
    impact: 'Medium - XSS attack surface reduced',
    remediation: 'Users should clear browser cache for optimal security.'
  },
  {
    id: '4',
    title: 'JWT Token Rotation Implemented',
    summary: 'Deployed automatic JWT token rotation with 15-minute expiry to enhance authentication security and reduce token hijacking risks.',
    description: 'We have implemented automatic JWT token rotation with a 15-minute expiry window to significantly enhance authentication security. This means that access tokens are now automatically refreshed every 15 minutes, reducing the window of opportunity for token hijacking attacks. Refresh tokens have a 7-day expiry and are securely stored with HttpOnly cookies. This implementation follows industry best practices and OWASP recommendations for token-based authentication.',
    priority: 'normal',
    category: 'Enhancement',
    date: '2025-10-15',
    cve: null,
    impact: 'Low - Enhanced token security',
    remediation: 'Users may need to re-authenticate more frequently.'
  },
  {
    id: '5',
    title: 'API Rate Limiting Enhanced',
    summary: 'Strengthened API rate limiting rules to prevent DDoS attacks and brute force login attempts. New limits: 100 req/min per IP.',
    description: 'We have significantly enhanced our API rate limiting infrastructure to protect against DDoS attacks and brute force login attempts. The new rate limits are set to 100 requests per minute per IP address for general API endpoints, with stricter limits of 5 login attempts per minute for authentication endpoints. Rate limiting is implemented using Redis for distributed rate limiting across multiple servers. Legitimate users should not be affected by these limits under normal usage patterns.',
    priority: 'high',
    category: 'Security Update',
    date: '2025-10-10',
    cve: null,
    impact: 'Low - Better protection against attacks',
    remediation: 'No user action required.'
  },
  {
    id: '6',
    title: 'File Upload Security Hardening',
    summary: 'Implemented advanced file validation including MIME type checking, virus scanning, and size restrictions to prevent malicious uploads.',
    description: 'We have implemented comprehensive file upload security measures to protect against malicious file uploads. This includes MIME type validation to ensure only allowed file types are accepted, integration with ClamAV for real-time virus scanning of all uploaded files, file size restrictions (maximum 50MB), automatic file renaming using UUIDs to prevent path traversal attacks, and storage of uploaded files outside the web root. All uploaded files are quarantined and scanned before being made available to users.',
    priority: 'urgent',
    category: 'Security Patch',
    date: '2025-10-05',
    cve: 'CVE-2025-9012',
    impact: 'High - Malicious upload prevention',
    remediation: 'Re-scan of existing uploads in progress.'
  },
  {
    id: '7',
    title: 'Dependency Vulnerability Scan Complete',
    summary: 'Completed quarterly security scan of all dependencies. Updated 12 packages with known vulnerabilities to latest secure versions.',
    description: 'Our quarterly dependency vulnerability scan has been completed successfully. We identified and updated 12 packages that had known security vulnerabilities to their latest secure versions. The scan covered both frontend (npm) and backend (Python) dependencies using industry-standard tools like npm audit, Snyk, and Safety. All critical and high-severity vulnerabilities have been resolved. We maintain a continuous monitoring process to stay informed about new vulnerabilities in our dependency chain.',
    priority: 'normal',
    category: 'Maintenance',
    date: '2025-10-01',
    cve: null,
    impact: 'Low - Reduced dependency vulnerabilities',
    remediation: 'Automated monitoring continues.'
  },
  {
    id: '8',
    title: 'SSL/TLS Certificate Renewed',
    summary: 'Renewed SSL/TLS certificates for all production domains. Upgraded to TLS 1.3 for enhanced encryption and performance.',
    description: 'We have successfully renewed SSL/TLS certificates for all production domains and upgraded to TLS 1.3, the latest version of the Transport Layer Security protocol. TLS 1.3 offers improved security by removing support for older, vulnerable cipher suites and includes performance enhancements through a faster handshake process. All certificates are now valid for the next 12 months and we have automated the renewal process to prevent any service disruptions. We have also deprecated support for TLS 1.0 and 1.1 as recommended by security standards.',
    priority: 'normal',
    category: 'Maintenance',
    date: '2025-09-28',
    cve: null,
    impact: 'Low - Improved encryption and performance',
    remediation: 'Users on very old browsers may need to upgrade.'
  }
]

export const UpdatesSection: FC = () => {
  const [openDialogId, setOpenDialogId] = useState<string | null>(null)

  const getPriorityConfig = (priority: string) => {
    switch (priority) {
      case 'urgent':
        return {
          icon: AlertCircle,
          dotColor: 'bg-red-500',
          label: 'Urgent',
        }
      case 'high':
        return {
          icon: AlertTriangle,
          dotColor: 'bg-amber-500',
          label: 'High',
        }
      default:
        return {
          icon: Info,
          dotColor: 'bg-blue-500',
          label: 'Normal',
        }
    }
  }

  return (
    <section id="updates" className="py-20 bg-background">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl md:text-5xl font-bold mb-4">
            Latest{' '}
            <span className="bg-clip-text text-transparent bg-gradient-to-r from-primary to-secondary">
              Updates
            </span>
          </h2>
          <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
            Stay informed with the latest announcements and news from our QA team.
          </p>
        </div>

        {/* Updates Slider */}
        <InfiniteSlider speed={50} speedOnHover={30} gap={24} paused={openDialogId !== null}>
          {dummySecurityUpdates.map((update) => {
            const config = getPriorityConfig(update.priority)
            const Icon = config.icon

            return (
              <MorphingDialog
                key={update.id}
                transition={{
                  type: 'spring',
                  bounce: 0.05,
                  duration: 0.25,
                }}
              >
                <MorphingDialogTrigger
                  style={{
                    borderRadius: '12px',
                  }}
                  className={cn(
                    'group flex flex-col w-[380px] h-[280px]',
                    'bg-card hover:bg-accent/5',
                    'border border-border',
                    'shadow-sm hover:shadow-lg',
                    'transition-all duration-200',
                    'cursor-pointer'
                  )}
                  onClick={() => setOpenDialogId(update.id)}
                >
                  {/* Header */}
                  <div className="p-6 pb-4 space-y-3">
                    {/* Priority & Date Row */}
                    <div className="flex items-center justify-between">
                      <div className="flex items-center gap-2">
                        <div className={cn('w-2 h-2 rounded-full', config.dotColor)} />
                        <span className="text-xs font-medium text-muted-foreground">
                          {config.label}
                        </span>
                      </div>
                      <div className="flex items-center gap-1.5 text-xs text-muted-foreground">
                        <Calendar className="w-3 h-3" />
                        {new Date(update.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}
                      </div>
                    </div>

                    {/* Category & CVE Row */}
                    <div className="flex items-center justify-between">
                      <div className="flex items-center gap-1.5">
                        <Shield className="w-3.5 h-3.5 text-muted-foreground" />
                        <MorphingDialogSubtitle className="text-xs text-muted-foreground font-medium">
                          {update.category}
                        </MorphingDialogSubtitle>
                      </div>
                      {update.cve && (
                        <span className="text-xs text-muted-foreground font-mono">
                          {update.cve}
                        </span>
                      )}
                    </div>
                  </div>

                  {/* Content */}
                  <div className="px-6 pb-6 flex-1 flex flex-col">
                    <MorphingDialogTitle className="text-base font-semibold mb-2 text-foreground line-clamp-2 leading-snug">
                      {update.title}
                    </MorphingDialogTitle>
                    <p className="text-sm text-muted-foreground line-clamp-4 flex-1 leading-relaxed">
                      {update.summary}
                    </p>

                    {/* Footer */}
                    <div className="mt-4 flex items-center text-sm text-foreground/60 group-hover:text-foreground font-medium transition-colors">
                      <span>View details</span>
                      <svg className="w-4 h-4 ml-1 group-hover:translate-x-0.5 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                      </svg>
                    </div>
                  </div>
                </MorphingDialogTrigger>

                <MorphingDialogContainer onClick={(e) => {
                  // Close dialog when clicking on backdrop
                  if (e.target === e.currentTarget) {
                    setOpenDialogId(null)
                  }
                }}>
                  <MorphingDialogContent
                    style={{
                      borderRadius: '24px',
                    }}
                    className="pointer-events-auto relative flex h-auto w-full flex-col overflow-hidden border border-zinc-950/10 bg-white dark:border-zinc-50/10 dark:bg-zinc-900 sm:w-[600px] max-h-[80vh]"
                  >
                    <div className="overflow-y-auto p-6">
                      {/* Header */}
                      <div className="mb-6">
                        <div className="flex items-center justify-between mb-4">
                          <div className="flex items-center gap-2">
                            <div className={cn('w-2.5 h-2.5 rounded-full', config.dotColor)} />
                            <span className="text-sm font-medium text-muted-foreground">
                              {config.label}
                            </span>
                          </div>
                          <div className="flex items-center gap-4 text-sm text-muted-foreground">
                            <div className="flex items-center gap-1.5">
                              <Calendar className="w-4 h-4" />
                              {new Date(update.date).toLocaleDateString()}
                            </div>
                            {update.cve && (
                              <span className="text-sm font-mono">
                                {update.cve}
                              </span>
                            )}
                          </div>
                        </div>

                        <div className="flex items-center gap-2 mb-4">
                          <Shield className="w-4 h-4 text-muted-foreground" />
                          <MorphingDialogSubtitle className="text-sm font-medium text-muted-foreground">
                            {update.category}
                          </MorphingDialogSubtitle>
                        </div>

                        <MorphingDialogTitle className="text-2xl font-bold text-foreground mb-2">
                          {update.title}
                        </MorphingDialogTitle>
                      </div>

                      {/* Content */}
                      <MorphingDialogDescription
                        disableLayoutAnimation
                        variants={{
                          initial: { opacity: 0, scale: 0.8, y: 100 },
                          animate: { opacity: 1, scale: 1, y: 0 },
                          exit: { opacity: 0, scale: 0.8, y: 100 },
                        }}
                      >
                        <div className="space-y-4">
                          <div>
                            <h4 className="font-semibold text-sm text-zinc-700 dark:text-zinc-300 mb-2">
                              Summary
                            </h4>
                            <p className="text-zinc-600 dark:text-zinc-400">
                              {update.summary}
                            </p>
                          </div>

                          <div>
                            <h4 className="font-semibold text-sm text-zinc-700 dark:text-zinc-300 mb-2">
                              Details
                            </h4>
                            <p className="text-zinc-600 dark:text-zinc-400">
                              {update.description}
                            </p>
                          </div>

                          <div className="grid grid-cols-1 gap-4 pt-4 border-t border-zinc-200 dark:border-zinc-800">
                            <div>
                              <h4 className="font-semibold text-sm text-zinc-700 dark:text-zinc-300 mb-1">
                                Impact
                              </h4>
                              <p className="text-zinc-600 dark:text-zinc-400 text-sm">
                                {update.impact}
                              </p>
                            </div>
                            <div>
                              <h4 className="font-semibold text-sm text-zinc-700 dark:text-zinc-300 mb-1">
                                Remediation
                              </h4>
                              <p className="text-zinc-600 dark:text-zinc-400 text-sm">
                                {update.remediation}
                              </p>
                            </div>
                          </div>
                        </div>
                      </MorphingDialogDescription>
                    </div>
                    <MorphingDialogClose
                      className="text-zinc-50"
                      onClick={() => setOpenDialogId(null)}
                    />
                  </MorphingDialogContent>
                </MorphingDialogContainer>
              </MorphingDialog>
            )
          })}
        </InfiniteSlider>
      </div>
    </section>
  )
}
