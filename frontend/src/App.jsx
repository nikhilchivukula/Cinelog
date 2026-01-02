import { useState } from 'react'
import HomePage from './pages/HomePage'
import Dashboard from './pages/Dashboard'

export default function App() {
  const [view, setView] = useState('home')

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow">
        <div className="max-w-6xl mx-auto px-4 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-indigo-600">CineLog</h1>
          <div className="space-x-4">
            <button
              onClick={() => setView('home')}
              className={`px-4 py-2 rounded ${
                view === 'home' ? 'bg-indigo-600 text-white' : 'text-gray-700 hover:bg-gray-200'
              }`}
            >
              Log Movie
            </button>
            <button
              onClick={() => setView('dashboard')}
              className={`px-4 py-2 rounded ${
                view === 'dashboard' ? 'bg-indigo-600 text-white' : 'text-gray-700 hover:bg-gray-200'
              }`}
            >
              Dashboard
            </button>
          </div>
        </div>
      </nav>

      <main className="max-w-6xl mx-auto px-4 py-8">
        {view === 'home' && <HomePage />}
        {view === 'dashboard' && <Dashboard />}
      </main>
    </div>
  )
}
