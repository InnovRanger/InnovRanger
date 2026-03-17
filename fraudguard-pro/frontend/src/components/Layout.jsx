import { Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function Layout({ children }) {
  const { userEmail, logout } = useAuth()
  return (
    <div className="min-h-screen">
      <nav className="bg-slate-900 text-white p-4 flex justify-between">
        <div className="space-x-4">
          <Link to="/dashboard">Dashboard</Link>
          <Link to="/transactions">Transactions</Link>
          <Link to="/alerts">Alerts</Link>
        </div>
        <div className="space-x-3">
          <span>{userEmail}</span>
          <button onClick={logout} className="bg-red-500 px-2 py-1 rounded">Logout</button>
        </div>
      </nav>
      <main className="p-6">{children}</main>
    </div>
  )
}
