import { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Lock, Mail, AlertCircle } from 'lucide-react';
import api from '../services/apiConfig';
import './Login.css';

function Login() {
  const navigate = useNavigate();
  const { login } = useAuth();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    try {
      const res = await api.post('/api/auth/login', { email, password });
      const { role, full_name } = res.data;
      // Store user info in localStorage for display in sidebar
      localStorage.setItem('karta_user_name', full_name);
      localStorage.setItem('karta_user_email', email);
      login(role as 'analyst' | 'admin');
      if (role === 'admin') navigate('/admin');
      else navigate('/analyst/new');
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Authentication failed. Check your credentials.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-page">
      <div className="login-container">
        <div className="login-left">
          <div className="login-brand">
            <div className="login-logo-box">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="white">
                <polygon points="12,2 22,20 2,20"/>
              </svg>
            </div>
            KARTA AI Core
          </div>
          <h1 className="login-headline">Enterprise Credit Intelligence Node</h1>
          <p className="login-subheadline">
            Authorized access only. Sign in to review credit appraisals, monitor systemic risk, and access early warning signals.
          </p>
          <div className="login-stats">
            <div className="stat"><span>99.9%</span>Uptime SLA</div>
            <div className="stat"><span>RBI</span>Compliant Infrastructure</div>
            <div className="stat"><span>AES-256</span>Encrypted Operations</div>
          </div>
        </div>

        <div className="login-right">
          <div className="login-card">
            <div className="login-card-header">
              <h2>Secure Portal Access</h2>
              <p>Sign in with your organizational credentials</p>
            </div>

            <form onSubmit={handleSubmit} className="login-form">
              {error && (
                <div className="register-error">
                  <AlertCircle size={14} /> {error}
                </div>
              )}

              <div className="login-field">
                <label>Email / Employee ID</label>
                <div className="input-wrap">
                  <Mail size={16} className="input-icon" />
                  <input
                    type="text"
                    required
                    placeholder="e.g. emp_1028@nbfc.com"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                  />
                </div>
              </div>

              <div className="login-field">
                <label>Access Password</label>
                <div className="input-wrap">
                  <Lock size={16} className="input-icon" />
                  <input
                    type="password"
                    required
                    placeholder="••••••••••••"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                  />
                </div>
              </div>

              <button type="submit" className="login-submit" disabled={loading}>
                {loading ? 'Authenticating...' : 'Authenticate User'}
              </button>
            </form>

            <div className="login-register-link">
              Don't have access?{' '}
              <Link to="/register">Request System Access →</Link>
            </div>

            <div className="login-footer">
              <Lock size={12} /> Confidential System. Unauthorized access is strictly prohibited and monitored.
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Login;
