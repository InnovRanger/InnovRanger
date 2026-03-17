import { useLocation, useNavigate } from 'react-router-dom'
import { useState } from 'react'
import api from '../api/client'

export default function OtpPage() {
  const navigate = useNavigate()
  const location = useLocation()
  const [email, setEmail] = useState(location.state?.email || '')
  const [otp, setOtp] = useState('')

  const submit = async (e) => {
    e.preventDefault()
    await api.post('/auth/verify-otp', { email, otp })
    navigate('/')
  }

  return <form onSubmit={submit} className="max-w-md mx-auto mt-20 bg-white p-6 rounded shadow space-y-4">
    <h1 className="text-xl font-bold">OTP Verification</h1>
    <input className="w-full border p-2" placeholder="Email" value={email} onChange={e => setEmail(e.target.value)} />
    <input className="w-full border p-2" placeholder="6-digit OTP" value={otp} onChange={e => setOtp(e.target.value)} />
    <button className="bg-blue-600 text-white px-4 py-2 rounded">Verify</button>
  </form>
}
