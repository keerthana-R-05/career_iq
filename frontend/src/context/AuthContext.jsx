import { createContext, useContext, useEffect, useState } from 'react'
import { api, getToken } from '../services/api'
const AuthContext = createContext(null)
export function AuthProvider({children}) {
  const [user,setUser] = useState(null)
  const [loading,setLoading] = useState(Boolean(getToken()))
  useEffect(()=>{ if(getToken()) api('/api/profile/me').then(setUser).catch(()=>localStorage.removeItem('careeriq_token')).finally(()=>setLoading(false)) },[])
  async function login(email,password){ const d=await api('/api/auth/login',{method:'POST',body:JSON.stringify({email,password})}); localStorage.setItem('careeriq_token',d.access_token); setUser({name:d.name,email}) }
  async function register(name,email,password){ const d=await api('/api/auth/register',{method:'POST',body:JSON.stringify({name,email,password})}); localStorage.setItem('careeriq_token',d.access_token); setUser({name:d.name,email}) }
  function logout(){localStorage.removeItem('careeriq_token');setUser(null)}
  return <AuthContext.Provider value={{user,loading,login,register,logout}}>{children}</AuthContext.Provider>
}
export const useAuth=()=>useContext(AuthContext)
