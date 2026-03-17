import { useEffect, useState } from 'react'
import { Bar, Line, Pie } from 'react-chartjs-2'
import { Chart, BarElement, CategoryScale, LinearScale, PointElement, LineElement, ArcElement } from 'chart.js'
import api from '../api/client'

Chart.register(BarElement, CategoryScale, LinearScale, PointElement, LineElement, ArcElement)

export default function DashboardPage() {
  const [analytics, setAnalytics] = useState(null)

  useEffect(() => {
    api.get('/analytics').then((res) => setAnalytics(res.data)).catch(() => {})
  }, [])

  if (!analytics) return <div>Loading analytics...</div>

  return <div className="grid md:grid-cols-2 gap-4">
    <div className="bg-white p-4 rounded shadow"><Pie data={{labels:['Fraud','Legitimate'], datasets:[{data:[analytics.fraud_vs_legitimate.fraud, analytics.fraud_vs_legitimate.legitimate]}]}} /></div>
    <div className="bg-white p-4 rounded shadow"><Line data={{labels:analytics.fraud_trend.map(x=>x.date), datasets:[{label:'Fraud trend', data:analytics.fraud_trend.map(x=>x.count)}]}} /></div>
    <div className="bg-white p-4 rounded shadow md:col-span-2"><Bar data={{labels:analytics.high_risk_locations.map(x=>x.location), datasets:[{label:'Risk score', data:analytics.high_risk_locations.map(x=>x.risk)}]}} /></div>
  </div>
}
