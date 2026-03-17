import { useEffect, useState } from 'react'
import api from '../api/client'

export default function TransactionsPage() {
  const [transactions, setTransactions] = useState([])

  useEffect(() => {
    api.get('/transactions').then((res) => setTransactions(res.data)).catch(() => {})
  }, [])

  return <div className="bg-white rounded shadow p-4">
    <h2 className="text-xl font-bold mb-4">Transaction Monitoring</h2>
    <table className="w-full text-left">
      <thead><tr><th>Amount</th><th>Location</th><th>Risk</th><th>Status</th></tr></thead>
      <tbody>{transactions.map(tx => <tr key={tx.transaction_id} className="border-t"><td>{tx.amount}</td><td>{tx.location}</td><td>{tx.risk_score.toFixed(2)}</td><td>{tx.status}</td></tr>)}</tbody>
    </table>
  </div>
}
