import { Bar } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js'

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
)

export default function PlatformChart({ data }) {
  const chartData = {
    labels: data.map(item => item.platform),
    datasets: [
      {
        label: 'Watch Count',
        data: data.map(item => item.count),
        backgroundColor: '#6366f1',
      },
    ],
  }

  return (
    <div className="bg-white p-6 rounded-lg shadow">
      <h2 className="text-xl font-semibold mb-4">Platforms</h2>
      <Bar data={chartData} />
    </div>
  )
}
