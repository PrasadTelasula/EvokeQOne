/**
 * Custom hook for fetching updates
 */
import { useState, useEffect } from 'react'
import { getUpdates } from '@/services/api'
import type { Update } from '@/types/updates.types'

interface UseUpdatesReturn {
  data: Update[]
  loading: boolean
  error: Error | null
  refetch: () => Promise<void>
}

export const useUpdates = (limit?: number): UseUpdatesReturn => {
  const [data, setData] = useState<Update[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<Error | null>(null)

  const fetchData = async () => {
    try {
      setLoading(true)
      setError(null)
      const result = await getUpdates(limit)
      setData(result)
    } catch (err) {
      setError(err as Error)
      console.error('Error fetching updates:', err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
  }, [limit])

  return { data, loading, error, refetch: fetchData }
}
