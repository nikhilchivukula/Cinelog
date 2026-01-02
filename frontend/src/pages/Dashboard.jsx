import { useEffect, useState } from 'react'
import {
  getStats,
  getTimeline,
  getGenres,
  getPlatforms,
} from '../services/api'
import GenreChart from '../components/GenreChart'
import PlatformChart from '../components/PlatformChart'
import WatchHistory from '../components/WatchHistory'

export default function Dashboard() {
  const [stats, setStats] = useState(null)
  const [timeline, setTimeline] = useState(null)
  const [genres, setGenres] = useState(null)
  const [platforms, setPlatforms] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    const loadData = async () => {
      try {
        const [statsRes, timelineRes, genresRes, platformsRes] = await Promise.all([
          getStats(),
          getTimeline(),
          getGenres(),
          getPlatforms(),
        ])
        setStats(statsRes.data)
        setTimeline(timelineRes.data)
        setGenres(genresRes.data)
        setPlatforms(platformsRes.data)
      } catch (err) {
        setError('Failed to load dashboard data')
        console.error(err)
      } finally {
        setLoading(false)
      }
    }
    loadData()
  }, [])

  if (loading) {
    return <div className="text-center text-gray-600">Loading dashboard...</div>
  }

  if (error) {
    return <div className="text-center text-red-600">{error}</div>
  }

  return (
    <div className="space-y-8">
      {/* Stats Grid */}
      {stats && (
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="bg-white p-6 rounded-lg shadow">
            <p className="text-gray-600 text-sm">Total Watched</p>
            <p className="text-3xl font-bold text-indigo-600">{stats.total_watched}</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow">
            <p className="text-gray-600 text-sm">Avg Rating</p>
            <p className="text-3xl font-bold text-indigo-600">
              {stats.avg_rating.toFixed(1)}/10
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow">
            <p className="text-gray-600 text-sm">Unique Movies</p>
            <p className="text-3xl font-bold text-indigo-600">{stats.total_unique_movies}</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow">
            <p className="text-gray-600 text-sm">Hours Watched</p>
            <p className="text-3xl font-bold text-indigo-600">{stats.total_hours_watched}</p>
          </div>
        </div>
      )}

      {/* Charts */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        {genres && <GenreChart data={genres} />}
        {platforms && <PlatformChart data={platforms} />}
      </div>

      {/* Timeline */}
      {timeline && Object.keys(timeline).length > 0 && (
        <WatchHistory timeline={timeline} />
      )}
    </div>
  )
}
