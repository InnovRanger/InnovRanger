import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../api/client'
import { useAuth } from '../context/AuthContext'

export default function LoginPage() {
  const { login } = useAuth()
  const navigate = useNavigate()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  const submit = async (e) => {
    e.preventDefault()
    const { data } = await api.post('/auth/login', { email, password })
    login(email, data.access_token, data.refresh_token)
    navigate('/dashboard')
  }

  return <form onSubmit={submit} className="max-w-md mx-auto mt-20 bg-white p-6 rounded shadow space-y-4">
    <h1 className="text-2xl font-bold">FraudGuard Login</h1>
    <input className="w-full border p-2" placeholder="Email" value={email} onChange={e => setEmail(e.target.value)} />
    <input type="password" className="w-full border p-2" placeholder="Password" value={password} onChange={e => setPassword(e.target.value)} />
    <button className="bg-blue-600 text-white px-4 py-2 rounded">Login</button>
  </form>
}
