import { type FC, useEffect, useState } from 'react'
import { AdminLayout } from '../../components/layout/AdminLayout'
import { Card, CardContent, CardHeader, CardTitle } from '../../components/ui/card'
import { Users, Bell, Wrench, BookOpen, FlaskConical, Activity } from 'lucide-react'
import { teamService } from '../../services/teamService'
import { updatesService } from '../../services/updatesService'
import { toolsService } from '../../services/toolsService'
import { resourcesService } from '../../services/resourcesService'
import { researchService } from '../../services/researchService'
import { LoadingSpinner } from '../../components/shared/LoadingSpinner'
import { ErrorMessage } from '../../components/shared/ErrorMessage'

interface Stats {
  teamMembers: number
  updates: number
  tools: number
  resources: number
  research: number
}

export const Dashboard: FC = () => {
  const [stats, setStats] = useState<Stats | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const [team, updates, tools, resources, research] = await Promise.all([
          teamService.getAll({ is_active: true }),
          updatesService.getAll({ is_active: true }),
          toolsService.getAll({ is_active: true }),
          resourcesService.getAll({ is_active: true }),
          researchService.getAll({ is_active: true }),
        ])

        setStats({
          teamMembers: team.length,
          updates: updates.length,
          tools: tools.length,
          resources: resources.length,
          research: research.length,
        })
      } catch (err: any) {
        setError(err.response?.data?.message || 'Failed to load dashboard statistics')
      } finally {
        setLoading(false)
      }
    }

    fetchStats()
  }, [])

  const statCards = stats
    ? [
        {
          title: 'Team Members',
          value: stats.teamMembers,
          icon: Users,
          color: 'text-blue-600',
          bgColor: 'bg-blue-100',
        },
        {
          title: 'Active Updates',
          value: stats.updates,
          icon: Bell,
          color: 'text-orange-600',
          bgColor: 'bg-orange-100',
        },
        {
          title: 'Tools',
          value: stats.tools,
          icon: Wrench,
          color: 'text-green-600',
          bgColor: 'bg-green-100',
        },
        {
          title: 'Resources',
          value: stats.resources,
          icon: BookOpen,
          color: 'text-purple-600',
          bgColor: 'bg-purple-100',
        },
        {
          title: 'Research Topics',
          value: stats.research,
          icon: FlaskConical,
          color: 'text-indigo-600',
          bgColor: 'bg-indigo-100',
        },
      ]
    : []

  return (
    <AdminLayout>
      <div className="space-y-8">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
          <p className="text-gray-500 mt-2">Overview of your QA portal content</p>
        </div>

        {loading ? (
          <div className="flex items-center justify-center py-12">
            <LoadingSpinner size="lg" text="Loading dashboard..." />
          </div>
        ) : error ? (
          <ErrorMessage message={error} />
        ) : (
          <>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-6">
              {statCards.map((stat) => {
                const Icon = stat.icon
                return (
                  <Card key={stat.title}>
                    <CardHeader className="flex flex-row items-center justify-between pb-2">
                      <CardTitle className="text-sm font-medium text-gray-600">
                        {stat.title}
                      </CardTitle>
                      <div className={`p-2 rounded-lg ${stat.bgColor}`}>
                        <Icon className={`w-5 h-5 ${stat.color}`} />
                      </div>
                    </CardHeader>
                    <CardContent>
                      <div className="text-3xl font-bold">{stat.value}</div>
                    </CardContent>
                  </Card>
                )
              })}
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Activity className="w-5 h-5" />
                    Quick Actions
                  </CardTitle>
                </CardHeader>
                <CardContent className="space-y-3">
                  <a
                    href="/admin/team"
                    className="block p-4 rounded-lg border border-gray-200 hover:bg-gray-50 transition-colors"
                  >
                    <h3 className="font-medium text-gray-900">Manage Team Members</h3>
                    <p className="text-sm text-gray-500 mt-1">
                      Add, edit, or remove team member profiles
                    </p>
                  </a>
                  <a
                    href="/admin/updates"
                    className="block p-4 rounded-lg border border-gray-200 hover:bg-gray-50 transition-colors"
                  >
                    <h3 className="font-medium text-gray-900">Post New Update</h3>
                    <p className="text-sm text-gray-500 mt-1">
                      Create announcements and team updates
                    </p>
                  </a>
                  <a
                    href="/admin/resources"
                    className="block p-4 rounded-lg border border-gray-200 hover:bg-gray-50 transition-colors"
                  >
                    <h3 className="font-medium text-gray-900">Upload Resources</h3>
                    <p className="text-sm text-gray-500 mt-1">
                      Add training materials and documentation
                    </p>
                  </a>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle>System Information</CardTitle>
                </CardHeader>
                <CardContent className="space-y-3">
                  <div className="flex justify-between items-center py-2 border-b">
                    <span className="text-sm text-gray-600">Version</span>
                    <span className="text-sm font-medium">1.0.0</span>
                  </div>
                  <div className="flex justify-between items-center py-2 border-b">
                    <span className="text-sm text-gray-600">Last Updated</span>
                    <span className="text-sm font-medium">
                      {new Date().toLocaleDateString()}
                    </span>
                  </div>
                  <div className="flex justify-between items-center py-2">
                    <span className="text-sm text-gray-600">Environment</span>
                    <span className="text-sm font-medium">Production</span>
                  </div>
                </CardContent>
              </Card>
            </div>
          </>
        )}
      </div>
    </AdminLayout>
  )
}
