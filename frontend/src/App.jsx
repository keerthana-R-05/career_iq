import { Routes, Route, Navigate } from 'react-router-dom'
import AppLayout from './layouts/AppLayout'
import ProtectedRoute from './components/common/ProtectedRoute'
import AuthPage from './pages/AuthPage'
import Dashboard from './pages/Dashboard'
import ResumeAnalysis from './pages/ResumeAnalysis'
import Assessments from './pages/Assessments'
import LanguageAssessment from './pages/LanguageAssessment'
import Results from './pages/Results'
import Jobs from './pages/Jobs'
import Learning from './pages/Learning'
import Account from './pages/Account'
function SecureLayout(){return <ProtectedRoute><AppLayout/></ProtectedRoute>}
export default function App(){return <Routes><Route path="/login" element={<AuthPage/>}/><Route path="/register" element={<AuthPage mode="register"/>}/><Route element={<SecureLayout/>}><Route path="/dashboard" element={<Dashboard/>}/><Route path="/resume" element={<ResumeAnalysis/>}/><Route path="/assessments" element={<Assessments/>}/><Route path="/language" element={<LanguageAssessment/>}/><Route path="/results" element={<Results/>}/><Route path="/jobs" element={<Jobs/>}/><Route path="/learning" element={<Learning/>}/><Route path="/account" element={<Account/>}/></Route><Route path="*" element={<Navigate to="/dashboard" replace/>}/></Routes>}
