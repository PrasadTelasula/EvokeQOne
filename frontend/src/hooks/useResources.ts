/**
 * Custom hook for fetching resources
 */
import { useState, useEffect } from 'react'
import { getResources } from '@/services/api'
import type { Resource } from '@/types/resources.types'

interface UseResourcesReturn {
  data: Resource[]
  loading: boolean
  error: Error | null
  refetch: () => Promise<void>
}

export const useResources = (type?: string): UseResourcesReturn => {
  const [data, setData] = useState<Resource[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<Error | null>(null)

  const fetchData = async () => {
  try {
      setLoading(true)
      setError(null)
      const result = await getResources(type)
      setData(result)
    } catch (err) {
      setError(err as Error)
      console.error('Error fetching resources:', err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
  }, [type])

  return { data, loading, error, refetch: fetchData }
}
