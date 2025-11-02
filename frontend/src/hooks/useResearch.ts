/**
 * Custom hook for fetching research topics
 */
import { useState, useEffect } from 'react'
import { getResearch } from '@/services/api'

export interface Research {
  id: string
  title: string
  description: string
  status: 'ongoing' | 'completed' | 'planned'
  lead_researcher: string
  tags: string[]
  document_url?: string
  is_active: boolean
  display_order: number
  created_at: string
  updated_at: string
  created_by: string
}

interface UseResearchReturn {
  data: Research[]
  loading: boolean
  error: Error | null
  refetch: () => Promise<void>
}

export const useResearch = (): UseResearchReturn => {
  const [data, setData] = useState<Research[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<Error | null>(null)

  const fetchData = async () => {
    try {
      setLoading(true)
      setError(null)
      const result = await getResearch()
      setData(result)
    } catch (err) {
      setError(err as Error)
      console.error('Error fetching research:', err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
  }, [])

  return { data, loading, error, refetch: fetchData }
}
