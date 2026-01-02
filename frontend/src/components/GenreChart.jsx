import { Pie } from 'react-chartjs-2'
import { Chart as ChartJS, ArcElement, Tooltip, Legend } from 'chart.js'

ChartJS.register(ArcElement, Tooltip, Legend)

export default function GenreChart({ data }) {
  const chartData = {
    labels: data.map(item => item.genre),
    datasets: [
      {
        data: data.map(item => item.count),
        backgroundColor: [
          '#6366f1',
          '#ec4899',
          '#f59e0b',
          '#10b981',
          '#3b82f6',
          '#8b5cf6',
        ],
      },
    ],
  }

  return (
    <div className="bg-white p-6 rounded-lg shadow">
      <h2 className="text-xl font-semibold mb-4">Genres</h2>
      <Pie data={chartData} />
    </div>
  )
}
