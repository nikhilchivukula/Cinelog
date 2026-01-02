import axios from 'axios'

const API_BASE_URL = '/api'

const api = axios.create({
  baseURL: API_BASE_URL,
})

export const createEntry = (text) => api.post('/entries', { text })
export const listEntries = () => api.get('/entries')
export const getEntry = (id) => api.get(`/entries/${id}`)
export const updateEntry = (id, updates) => api.put(`/entries/${id}`, updates)
export const deleteEntry = (id) => api.delete(`/entries/${id}`)

export const getMovie = (tmdbId) => api.get(`/movies/${tmdbId}`)

export const getStats = () => api.get('/dashboard/stats')
export const getTimeline = () => api.get('/dashboard/timeline')
export const getGenres = () => api.get('/dashboard/genres')
export const getPlatforms = () => api.get('/dashboard/platforms')

export default api
