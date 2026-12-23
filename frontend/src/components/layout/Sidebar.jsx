import { NavLink } from 'react-router-dom'
import { LayoutDashboard, FileText, ClipboardCheck, Languages, ChartNoAxesCombined, BriefcaseBusiness, BookOpen, UserRound } from 'lucide-react'
const links=[
  ['/dashboard','Dashboard',LayoutDashboard],['/resume','Resume Analysis',FileText],
  ['/assessments','Assessments',ClipboardCheck],['/language','Language Assessment',Languages],
  ['/results','My Results',ChartNoAxesCombined],['/jobs','Find Jobs',BriefcaseBusiness],
  ['/learning','Learning Centre',BookOpen],['/account','Account',UserRound]
]
export default function Sidebar(){
 return <aside className="sidebar"><div className="brand"><span className="brand-mark">C</span><span>Career<span>IQ</span></span></div>
 <div className="nav-label">WORKSPACE</div><nav>{links.map(([to,label,Icon])=><NavLink key={to} to={to} className={({isActive})=>isActive?'nav-link active':'nav-link'}><Icon size={18}/>{label}</NavLink>)}</nav>
 <div className="sidebar-bottom"><div className="help-card"><strong>Build your future</strong><p>Assess. Learn. Grow.</p></div></div></aside>
}
