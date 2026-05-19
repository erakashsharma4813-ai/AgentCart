import { useState, useEffect } from 'react'
import { authAPI } from './services/api'
import LoginPage from './pages/LoginPage'
import Dashboard from './pages/Dashboard'

function App() {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)
  const [isLogin, setIsLogin] = useState(true)

  useEffect(() => {
    checkAuth()
  }, [])

  const checkAuth = async () => {
    const token = localStorage.getItem('token')
    if (token) {
      try {
        const response = await authAPI.getCurrentUser()
        setUser(response.data)
      } catch (error) {
        localStorage.removeItem('token')
      }
    }
    setLoading(false)
  }

  const handleLogin = async (credentials) => {
    try {
      const response = await authAPI.login(credentials)
      localStorage.setItem('token', response.data.access_token)
      await checkAuth()
    } catch (error) {
      throw error
    }
  }

  const handleRegister = async (userData) => {
    try {
      await authAPI.register(userData)
      const loginResponse = await authAPI.login({
        username: userData.username,
        password: userData.password,
      })
      localStorage.setItem('token', loginResponse.data.access_token)
      await checkAuth()
    } catch (error) {
      throw error
    }
  }

  const handleLogout = () => {
    localStorage.removeItem('token')
    setUser(null)
  }

  if (loading) {
    return <div className="loading">Loading...</div>
  }

  if (!user) {
    return (
      <LoginPage
        onLogin={handleLogin}
        onRegister={handleRegister}
        isLogin={isLogin}
        setIsLogin={setIsLogin}
      />
    )
  }

  return <Dashboard user={user} onLogout={handleLogout} />
}

export default App
