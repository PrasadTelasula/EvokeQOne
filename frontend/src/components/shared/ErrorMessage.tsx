/**
 * Error Message Component
 */
import { type FC } from 'react'
import { AlertCircle } from 'lucide-react'
import { cn } from '@/lib/utils'

interface ErrorMessageProps {
  message?: string | Error
  className?: string
  onRetry?: () => void
}

export const ErrorMessage: FC<ErrorMessageProps> = ({ 
  message = 'An error occurred. Please try again.', 
  className,
  onRetry
}) => {
  const errorText = message instanceof Error ? message.message : message

  return (
    <div 
      className={cn(
        'flex flex-col items-center justify-center p-8 text-center',
        className
      )}
      role="alert"
      aria-live="assertive"
    >
      <AlertCircle className="w-12 h-12 text-destructive mb-4" aria-hidden="true" />
      <p className="text-lg font-semibold text-destructive mb-2">Oops! Something went wrong</p>
      <p className="text-sm text-muted-foreground mb-4">{errorText}</p>
      {onRetry && (
        <button
          onClick={onRetry}
          className="px-4 py-2 bg-primary text-primary-foreground rounded-md hover:bg-primary/90 transition-colors focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2"
        >
          Try Again
        </button>
      )}
    </div>
  )
}
