/**
 * Custom hook for fetching tools
 */
import { useState, useEffect } from 'react'
import { getTools } from '@/services/api'
import type { Tool } from '@/types/tools.types'

interface UseToolsReturn {
  data: Tool[]
  loading: boolean
  error: Error | null
  refetch: () => Promise<void>
}

export const useTools = (category?: string): UseToolsReturn => {
  const [data, setData] = useState<Tool[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<Error | null>(null)

  const fetchData = async () => {
    try {
      setLoading(true)
      setError(null)
      const result = await getTools(category)
      setData(result)
    } catch (err) {
      setError(err as Error)
      console.error('Error fetching tools:', err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
  }, [category])

  return { data, loading, error, refetch: fetchData }
}
