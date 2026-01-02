import { useState } from 'react'

export default function WatchHistory({ timeline }) {
  const [expandedDates, setExpandedDates] = useState({})

  const toggleDate = (date) => {
    setExpandedDates((prev) => ({
      ...prev,
      [date]: !prev[date],
    }))
  }

  const getStarRating = (rating) => {
    if (!rating) return null
    const fullStars = Math.floor(rating)
    const hasHalfStar = rating % 1 !== 0
    return (
      <div className="flex items-center gap-1">
        <span className="text-xl">
          {'★'.repeat(fullStars)}
          {hasHalfStar ? '½' : ''}
        </span>
        <span className="text-sm text-gray-600 ml-1">{rating}/10</span>
      </div>
    )
  }

  const formatDate = (dateStr) => {
    const date = new Date(dateStr + 'T00:00:00')
    return date.toLocaleDateString('en-US', {
      weekday: 'long',
      year: 'numeric',
      month: 'long',
      day: 'numeric',
    })
  }

  const getPlatformBadgeColor = (platform) => {
    if (!platform) return 'bg-gray-100 text-gray-800'
    const colors = {
      netflix: 'bg-red-100 text-red-800',
      hbo: 'bg-purple-100 text-purple-800',
      hbo_max: 'bg-purple-100 text-purple-800',
      amazon: 'bg-blue-100 text-blue-800',
      prime: 'bg-blue-100 text-blue-800',
      disney: 'bg-cyan-100 text-cyan-800',
      hulu: 'bg-green-100 text-green-800',
      theater: 'bg-yellow-100 text-yellow-800',
      cinema: 'bg-yellow-100 text-yellow-800',
    }
    return colors[platform?.toLowerCase()] || 'bg-gray-100 text-gray-800'
  }

  if (!timeline || Object.keys(timeline).length === 0) {
    return (
      <div className="bg-white p-8 rounded-lg shadow text-center text-gray-500">
        <p>No watch history yet. Add your first movie!</p>
      </div>
    )
  }

  return (
    <div className="bg-white rounded-lg shadow overflow-hidden">
      <div className="bg-gradient-to-r from-indigo-600 to-indigo-700 p-6">
        <h2 className="text-2xl font-bold text-white">Watch History</h2>
        <p className="text-indigo-100 text-sm mt-1">
          {Object.values(timeline).flat().length} entries
        </p>
      </div>

      <div className="divide-y">
        {Object.entries(timeline).map(([date, entries]) => (
          <div key={date} className="border-b last:border-b-0">
            {/* Date Header */}
            <button
              onClick={() => toggleDate(date)}
              className="w-full px-6 py-4 flex items-center justify-between hover:bg-gray-50 transition"
            >
              <div className="flex items-center gap-3">
                <span className="font-semibold text-gray-900 text-lg">
                  {formatDate(date)}
                </span>
                <span className="bg-indigo-100 text-indigo-700 px-3 py-1 rounded-full text-sm font-medium">
                  {entries.length} {entries.length === 1 ? 'film' : 'films'}
                </span>
              </div>
              {expandedDates[date] ? (
                <span className="text-gray-400 text-lg">▼</span>
              ) : (
                <span className="text-gray-400 text-lg">▶</span>
              )}
            </button>

            {/* Entries */}
            {expandedDates[date] && (
              <div className="bg-gray-50 px-6 py-4 space-y-4">
                {entries.map((entry, idx) => (
                  <div
                    key={idx}
                    className="bg-white border border-gray-200 rounded-lg p-4 hover:shadow-md transition"
                  >
                    <div className="flex gap-4">
                      {/* Poster */}
                      {entry.poster_url && (
                        <div className="flex-shrink-0">
                          <img
                            src={entry.poster_url}
                            alt={entry.title}
                            className="w-20 h-32 object-cover rounded-md shadow"
                          />
                        </div>
                      )}

                      {/* Content */}
                      <div className="flex-grow">
                        {/* Title & Year */}
                        <div className="mb-2">
                          <h3 className="text-lg font-bold text-gray-900">
                            {entry.title}
                            {entry.year && (
                              <span className="text-gray-500 font-normal ml-2">
                                ({entry.year})
                              </span>
                            )}
                          </h3>
                        </div>

                        {/* Genres */}
                        {entry.genres && entry.genres.length > 0 && (
                          <div className="flex flex-wrap gap-1 mb-3">
                            {entry.genres.slice(0, 3).map((genre) => (
                              <span
                                key={genre}
                                className="text-xs bg-gray-200 text-gray-700 px-2 py-1 rounded"
                              >
                                {genre}
                              </span>
                            ))}
                            {entry.genres.length > 3 && (
                              <span className="text-xs text-gray-500 px-2 py-1">
                                +{entry.genres.length - 3} more
                              </span>
                            )}
                          </div>
                        )}

                        {/* Runtime & Rating */}
                        <div className="flex items-center gap-4 mb-3">
                          {entry.runtime && (
                            <div className="text-sm text-gray-600">
                              ⏱ {entry.runtime} min
                            </div>
                          )}
                          {entry.rating && (
                            <div className="flex items-center">
                              {getStarRating(entry.rating)}
                            </div>
                          )}
                        </div>

                        {/* Platform & Review Row */}
                        <div className="space-y-2">
                          {entry.platform && (
                            <div className="flex items-center gap-2">
                              <span className={`text-xs font-semibold px-3 py-1 rounded-full ${getPlatformBadgeColor(entry.platform)}`}>
                                {entry.platform.toUpperCase()}
                              </span>
                            </div>
                          )}

                          {entry.review && (
                            <div className="bg-blue-50 border-l-4 border-blue-400 p-3 rounded">
                              <p className="text-sm text-gray-800 italic">
                                "{entry.review}"
                              </p>
                            </div>
                          )}
                        </div>

                        {/* Overview (if available) */}
                        {entry.overview && (
                          <div className="mt-3 pt-3 border-t border-gray-200">
                            <p className="text-xs text-gray-600 line-clamp-2">
                              {entry.overview}
                            </p>
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
