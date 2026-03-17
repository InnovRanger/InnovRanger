import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../api/client'

export default function RegisterPage() {
  const navigate = useNavigate()
  const [form, setForm] = useState({ email: '', password: '', role: 'user' })

  const submit = async (e) => {
    e.preventDefault()
    await api.post('/auth/register', form)
    await api.post('/auth/request-otp', { email: form.email })
    navigate('/otp', { state: { email: form.email } })
  }

  return <form onSubmit={submit} className="max-w-md mx-auto mt-20 bg-white p-6 rounded shadow space-y-4">
    <h1 className="text-2xl font-bold">Register</h1>
    <input className="w-full border p-2" placeholder="Email" value={form.email} onChange={e => setForm({ ...form, email: e.target.value })} />
    <input type="password" className="w-full border p-2" placeholder="Password" value={form.password} onChange={e => setForm({ ...form, password: e.target.value })} />
    <select className="w-full border p-2" value={form.role} onChange={e => setForm({ ...form, role: e.target.value })}>
      <option value="user">User</option>
      <option value="analyst">Analyst</option>
      <option value="admin">Admin</option>
    </select>
    <button className="bg-blue-600 text-white px-4 py-2 rounded">Create Account</button>
  </form>
}
