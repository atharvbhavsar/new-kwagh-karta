import { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { Shield, User, Mail, Building2, ArrowLeft, CheckCircle, AlertCircle } from 'lucide-react';
import api from '../services/apiConfig';
import './Login.css';

function Register() {
  const navigate = useNavigate();
  const [fullName, setFullName] = useState('');
  const [email, setEmail] = useState('');
  const [department, setDepartment] = useState('');
  const [requestedRole, setRequestedRole] = useState<'analyst' | 'admin'>('analyst');
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    try {
      await api.post('/api/auth/register', {
        full_name: fullName,
        email,
        department,
        requested_role: requestedRole
      });
      setSuccess(true);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Registration failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-page">
      <div className="login-container">
        {/* Left Panel */}
        <div className="login-left">
          <div className="login-brand">
            <div className="login-logo-box">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="white">
                <polygon points="12,2 22,20 2,20"/>
              </svg>
            </div>
            KARTA AI Core
          </div>
          <h1 className="login-headline">Request System Access</h1>
          <p className="login-subheadline">
            Submit your access request. An NBFC System Administrator will review and generate your login credentials within one business day.
          </p>
          <div className="login-stats">
            <div className="stat"><span>RBI</span>Compliant</div>
            <div className="stat"><span>AES-256</span>Encrypted</div>
            <div className="stat"><span>Admin</span>Reviewed</div>
          </div>
        </div>

        {/* Right Panel */}
        <div className="login-right">
          <div className="login-card">
            <div className="login-card-header">
              <Link to="/login" className="back-link">
                <ArrowLeft size={14} /> Back to Login
              </Link>
              <h2 style={{ marginTop: '0.75rem' }}>New Access Request</h2>
              <p>All fields required. Admin approval mandatory before system access.</p>
            </div>

            {success ? (
              <div className="register-success">
                <CheckCircle size={48} color="#16A34A" />
                <h3>Request Submitted!</h3>
                <p>Your access request has been sent to the System Administrator for review. You will receive your <strong>Employee ID</strong> and <strong>login password</strong> once approved.</p>
                <button className="login-submit" onClick={() => navigate('/login')}>
                  Return to Login
                </button>
              </div>
            ) : (
              <form onSubmit={handleSubmit} className="login-form">
                {error && (
                  <div className="register-error">
                    <AlertCircle size={14} /> {error}
                  </div>
                )}

                <div className="login-field">
                  <label>Access Role Requested</label>
                  <div className="login-role-selector">
                    <button type="button" className={`role-btn ${requestedRole === 'analyst' ? 'active' : ''}`} onClick={() => setRequestedRole('analyst')}>
                      <User size={16} /> Credit Analyst
                    </button>
                    <button type="button" className={`role-btn ${requestedRole === 'admin' ? 'active' : ''}`} onClick={() => setRequestedRole('admin')}>
                      <Shield size={16} /> System Admin
                    </button>
                  </div>
                </div>

                <div className="login-field">
                  <label>Full Name</label>
                  <div className="input-wrap">
                    <User size={16} className="input-icon" />
                    <input type="text" required placeholder="e.g. Atharv Bhavsar" value={fullName} onChange={e => setFullName(e.target.value)} />
                  </div>
                </div>

                <div className="login-field">
                  <label>Work Email Address</label>
                  <div className="input-wrap">
                    <Mail size={16} className="input-icon" />
                    <input type="email" required placeholder="e.g. atharv@nbfc.com" value={email} onChange={e => setEmail(e.target.value)} />
                  </div>
                </div>

                <div className="login-field">
                  <label>Department</label>
                  <div className="input-wrap">
                    <Building2 size={16} className="input-icon" />
                    <input type="text" placeholder="e.g. Credit Risk, Operations" value={department} onChange={e => setDepartment(e.target.value)} />
                  </div>
                </div>

                <button type="submit" className="login-submit" disabled={loading}>
                  {loading ? 'Submitting Request...' : 'Submit Access Request'}
                </button>
              </form>
            )}

            <div className="login-footer">
              <Shield size={12} /> Access requests are reviewed by NBFC System Administrators only.
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Register;
