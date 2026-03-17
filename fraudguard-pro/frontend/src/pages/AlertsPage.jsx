import { useEffect, useState } from 'react'
import api from '../api/client'

export default function AlertsPage() {
  const [alerts, setAlerts] = useState([])

  useEffect(() => {
    api.get('/alerts').then((res) => setAlerts(res.data)).catch(() => {})
  }, [])

  return <div className="bg-white rounded shadow p-4">
    <h2 className="text-xl font-bold mb-4">Fraud Alerts</h2>
    <ul className="space-y-2">{alerts.map(a => <li key={a.alert_id} className="border p-2 rounded">{a.reason} - Risk {a.risk_score}</li>)}</ul>
  </div>
}
