/**
 * Custom hook for fetching team members
 */
import { useState, useEffect } from 'react'
import { getTeamMembers } from '@/services/api'
import type { TeamMember } from '@/types/team.types'

interface UseTeamMembersReturn {
  data: TeamMember[]
  loading: boolean
  error: Error | null
  refetch: () => Promise<void>
}

export const useTeamMembers = (): UseTeamMembersReturn => {
  const [data, setData] = useState<TeamMember[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<Error | null>(null)

  const fetchData = async () => {
    try {
      setLoading(true)
      setError(null)
      const result = await getTeamMembers()
      setData(result)
    } catch (err) {
      setError(err as Error)
      console.error('Error fetching team members:', err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
  }, [])

  return { data, loading, error, refetch: fetchData }
}
