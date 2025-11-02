/**
 * Resources Section Component - Training materials and documentation
 */
import { type FC, useState } from 'react'
import { useResources } from '@/hooks/useResources'
import { LoadingSpinner } from '@/components/shared/LoadingSpinner'
import { ErrorMessage } from '@/components/shared/ErrorMessage'
import { FileText, Video, FileImage, Link as LinkIcon, Download, ExternalLink } from 'lucide-react'
import { cn } from '@/lib/utils'

type ResourceType = 'presentation' | 'video' | 'document' | 'link' | 'all'

export const ResourcesSection: FC = () => {
  const [selectedType, setSelectedType] = useState<ResourceType>('all')
  const { data: resources, loading, error, refetch } = useResources()

  const filteredResources = selectedType === 'all'
    ? resources
    : resources.filter((resource) => resource.resource_type === selectedType)

  const resourceTypes = [
    { id: 'all' as ResourceType, label: 'All', icon: FileText },
    { id: 'presentation' as ResourceType, label: 'Presentations', icon: FileImage },
    { id: 'video' as ResourceType, label: 'Videos', icon: Video },
    { id: 'document' as ResourceType, label: 'Documents', icon: FileText },
    { id: 'link' as ResourceType, label: 'Links', icon: LinkIcon },
  ]

  const getResourceIcon = (type: string) => {
    switch (type) {
      case 'presentation':
        return FileImage
      case 'video':
        return Video
      case 'document':
        return FileText
      case 'link':
        return LinkIcon
      default:
        return FileText
    }
  }

  if (loading) {
    return (
      <section id="resources" className="py-20">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <LoadingSpinner />
        </div>
      </section>
    )
  }

  if (error) {
    return (
      <section id="resources" className="py-20">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <ErrorMessage message={error} onRetry={refetch} />
        </div>
      </section>
    )
  }

  return (
    <section id="resources" className="py-20">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl md:text-5xl font-bold mb-4">
            Learning{' '}
            <span className="bg-clip-text text-transparent bg-gradient-to-r from-primary to-secondary">
              Resources
            </span>
          </h2>
          <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
            Access training materials, documentation, and knowledge resources.
          </p>
        </div>

        {/* Type Filters */}
        <div className="flex flex-wrap justify-center gap-2 mb-12">
          {resourceTypes.map((type) => {
            const Icon = type.icon
            return (
              <button
                key={type.id}
                onClick={() => setSelectedType(type.id)}
                className={cn(
                  'px-6 py-3 rounded-lg font-medium transition-all flex items-center gap-2',
                  'focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2',
                  selectedType === type.id
                    ? 'bg-primary text-primary-foreground shadow-lg'
                    : 'bg-card hover:bg-accent border hover:border-primary/50'
                )}
                aria-pressed={selectedType === type.id}
              >
                <Icon className="w-4 h-4" aria-hidden="true" />
                {type.label}
              </button>
            )
          })}
        </div>

        {/* Resources Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredResources.map((resource) => {
            const Icon = getResourceIcon(resource.resource_type)

            return (
              <div
                key={resource.id}
                className={cn(
                  'bg-card rounded-lg shadow-md hover:shadow-xl transition-all duration-300',
                  'border hover:border-primary/50 overflow-hidden group'
                )}
              >
                {/* Thumbnail or Icon */}
                <div className="relative aspect-video bg-gradient-to-br from-primary/10 to-secondary/10 flex items-center justify-center overflow-hidden">
                  {resource.thumbnail_url ? (
                    <img
                      src={resource.thumbnail_url}
                      alt={resource.title}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform"
                      loading="lazy"
                    />
                  ) : (
                    <Icon className="w-16 h-16 text-primary/50" aria-hidden="true" />
                  )}
                  
                  {/* Type Badge */}
                  <div className="absolute top-2 right-2 px-3 py-1 bg-black/70 text-white text-xs font-medium rounded-full backdrop-blur-sm">
                    {resource.resource_type}
                  </div>
                </div>

                {/* Resource Info */}
                <div className="p-6">
                  <h3 className="text-lg font-semibold mb-2 group-hover:text-primary transition-colors line-clamp-2">
                    {resource.title}
                  </h3>

                  <p className="text-sm text-muted-foreground mb-4 line-clamp-3">
                    {resource.description}
                  </p>

                  {/* Tags */}
                  {resource.tags && resource.tags.length > 0 && (
                    <div className="flex flex-wrap gap-2 mb-4">
                      {resource.tags.slice(0, 3).map((tag, index) => (
                        <span
                          key={index}
                          className="px-2 py-1 bg-muted text-xs rounded-md"
                        >
                          {tag}
                        </span>
                      ))}
                    </div>
                  )}

                  {/* Action Button */}
                  <a
                    href={resource.file_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className={cn(
                      'inline-flex items-center justify-center w-full px-4 py-2',
                      'bg-primary text-primary-foreground rounded-md text-sm font-medium',
                      'hover:bg-primary/90 focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2',
                      'transition-colors gap-2'
                    )}
                  >
                    {resource.resource_type === 'link' ? (
                      <>
                        <ExternalLink className="w-4 h-4" aria-hidden="true" />
                        Open Link
                      </>
                    ) : resource.resource_type === 'video' ? (
                      <>
                        <Video className="w-4 h-4" aria-hidden="true" />
                        Watch Video
                      </>
                    ) : (
                      <>
                        <Download className="w-4 h-4" aria-hidden="true" />
                        Download
                      </>
                    )}
                  </a>
                </div>
              </div>
            )
          })}
        </div>

        {filteredResources.length === 0 && (
          <div className="text-center py-12">
            <p className="text-muted-foreground">No resources found.</p>
          </div>
        )}
      </div>
    </section>
  )
}
