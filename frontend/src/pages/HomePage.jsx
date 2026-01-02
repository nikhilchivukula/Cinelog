import { useState } from 'react'
import { createEntry } from '../services/api'

export default function HomePage() {
  const [text, setText] = useState('')
  const [status, setStatus] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!text.trim()) {
      setError('Please enter some text')
      return
    }

    setLoading(true)
    setError(null)
    setStatus(null)

    try {
      const response = await createEntry(text)
      setStatus({
        type: 'success',
        title: response.data.movie.title,
        rating: response.data.rating,
        platform: response.data.platform,
      })
      setText('')
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        'Failed to log movie. Please try again.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex flex-col items-center justify-center min-h-[60vh]">
      <div className="w-full max-w-xl">
        <h1 className="text-4xl font-bold text-center mb-2">What did you watch?</h1>
        <p className="text-center text-gray-600 mb-8">
          Describe your movie or TV show experience in natural language
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="e.g., Watched Inception on Netflix last night, absolutely amazing! 9/10"
            className="w-full p-4 border-2 border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500 resize-none"
            rows="5"
            disabled={loading}
          />
          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 bg-indigo-600 text-white rounded-lg font-semibold hover:bg-indigo-700 disabled:bg-gray-400"
          >
            {loading ? 'Logging...' : 'Log Movie'}
          </button>
        </form>

        {error && (
          <div className="mt-6 p-4 bg-red-100 border border-red-400 rounded-lg text-red-700">
            {error}
          </div>
        )}

        {status && (
          <div className="mt-6 p-4 bg-green-100 border border-green-400 rounded-lg">
            <h2 className="font-semibold text-green-900 mb-2">
              ✓ Successfully logged!
            </h2>
            <p className="text-green-800 text-sm">
              <strong>{status.title}</strong>
            </p>
            {status.platform && (
              <p className="text-green-800 text-sm">
                Platform: <strong>{status.platform}</strong>
              </p>
            )}
            {status.rating && (
              <p className="text-green-800 text-sm">
                Rating: <strong>{status.rating}/10</strong>
              </p>
            )}
          </div>
        )}
      </div>
    </div>
  )
}
