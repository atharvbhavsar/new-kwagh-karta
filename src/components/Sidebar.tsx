import { Link, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { LayoutDashboard, FileText, Settings, Shield, LogOut, FileSearch, ShieldAlert, Users } from 'lucide-react';
import './Sidebar.css';

function Sidebar() {
  const { role, logout } = useAuth();
  const location = useLocation();

  const analystLinks = [
    { name: 'New Analysis', path: '/analyst/new', icon: FileSearch },
    { name: 'My Portfolio', path: '/analyst/portfolio', icon: LayoutDashboard },
  ];

  const adminLinks = [
    { name: 'System Overview', path: '/admin', icon: LayoutDashboard },
    { name: 'Portfolio Monitor', path: '/admin/portfolio', icon: FileText },
    { name: 'Risk Config', path: '/admin/risk', icon: Settings },
    { name: 'Audit Logs', path: '/admin/audit', icon: ShieldAlert },
    { name: 'User Management', path: '/admin/users', icon: Users },
  ];

  const links = role === 'admin' ? adminLinks : analystLinks;

  return (
    <aside className="karta-sidebar">
      <div className="ks-brand">
        <div className="ks-logo">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
            <polygon points="12,2 22,20 2,20"/>
          </svg>
        </div>
        <div>
          <div className="ks-title">KARTA AI</div>
          <div className="ks-role">{role === 'admin' ? 'Risk Admin Node' : 'Analyst Node'}</div>
        </div>
      </div>

      <nav className="ks-nav">
        {links.map(l => {
          const isActive = location.pathname === l.path || (l.path !== '/admin' && location.pathname.startsWith(l.path));
          return (
            <Link key={l.name} to={l.path} className={`ks-link ${isActive ? 'active' : ''}`}>
              <l.icon size={18} /> {l.name}
            </Link>
          );
        })}
      </nav>

      <div className="ks-footer">
        <div className="ks-user">
          <Shield size={16} />
          {localStorage.getItem('karta_user_email') || (role === 'admin' ? 'sys_admin@nbfc.com' : 'emp_1028@nbfc.com')}
        </div>
        <button className="ks-logout" onClick={logout}>
          <LogOut size={16} /> Sign Out
        </button>
      </div>
    </aside>
  );
}

export default Sidebar;
