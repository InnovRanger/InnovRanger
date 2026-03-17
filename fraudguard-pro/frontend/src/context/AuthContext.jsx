import { createContext, useContext, useState } from 'react'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [userEmail, setUserEmail] = useState(localStorage.getItem('user_email'))

  const login = (email, accessToken, refreshToken) => {
    localStorage.setItem('user_email', email)
    localStorage.setItem('access_token', accessToken)
    localStorage.setItem('refresh_token', refreshToken)
    setUserEmail(email)
  }

  const logout = () => {
    localStorage.clear()
    setUserEmail(null)
  }

  return <AuthContext.Provider value={{ userEmail, login, logout }}>{children}</AuthContext.Provider>
}

export const useAuth = () => useContext(AuthContext)
