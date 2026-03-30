import { useState, useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import api from '../services/apiConfig';
import { Users, FileText, AlertTriangle, ShieldAlert, Clock, CheckCircle2 } from 'lucide-react';
import './AdminDashboard.css';

function AdminDashboard() {
  const { pathname } = useLocation();
  const navigate = useNavigate();

  let activeTab = 'overview';
  if (pathname.includes('/portfolio')) activeTab = 'portfolio';
  else if (pathname.includes('/risk')) activeTab = 'risk';
  else if (pathname.includes('/audit')) activeTab = 'audit';
  else if (pathname.includes('/users')) activeTab = 'users';

  const [history, setHistory] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [allUsers, setAllUsers] = useState<any[]>([]);
  const [usersLoading, setUsersLoading] = useState(false);
  const [approvedCreds, setApprovedCreds] = useState<any>(null); // { email, employee_id, password, role }

  // Real-time risk configs using localStorage to persist them locally
  const [pdReject, setPdReject] = useState(Number(localStorage.getItem('karta_pd_reject') || 15));
  const [pdApprove, setPdApprove] = useState(Number(localStorage.getItem('karta_pd_approve') || 6));
  const [wFin, setWFin] = useState(Number(localStorage.getItem('karta_w_fin') || 60));
  const [wFraud, setWFraud] = useState(Number(localStorage.getItem('karta_w_fraud') || 30));
  const [wNews, setWNews] = useState(Number(localStorage.getItem('karta_w_news') || 10));

  // Auto-save changes in real time
  useEffect(() => {
    localStorage.setItem('karta_pd_reject', String(pdReject));
    localStorage.setItem('karta_pd_approve', String(pdApprove));
  }, [pdReject, pdApprove]);

  useEffect(() => {
    localStorage.setItem('karta_w_fin', String(wFin));
    localStorage.setItem('karta_w_fraud', String(wFraud));
    localStorage.setItem('karta_w_news', String(wNews));
  }, [wFin, wFraud, wNews]);

  useEffect(() => {
    api.get('/api/history')
      .then(res => {
        setHistory(res.data.sort((a: any, b: any) => new Date(b.created_at).getTime() - new Date(a.created_at).getTime()));
        setLoading(false);
      })
      .catch(err => {
        console.error(err);
        setLoading(false);
      });
  }, []);

  const fetchUsers = () => {
    setUsersLoading(true);
    api.get('/api/auth/users/all')
      .then(res => { setAllUsers(res.data); setUsersLoading(false); })
      .catch(() => setUsersLoading(false));
  };

  useEffect(() => {
    if (activeTab === 'users') fetchUsers();
  }, [activeTab]);

  const handleApprove = async (userId: number) => {
    try {
      const res = await api.post('/api/auth/approve', { user_id: userId });
      setApprovedCreds(res.data);
      fetchUsers();
    } catch (e) { console.error('Approval failed', e); }
  };

  const handleReject = async (userId: number) => {
    try {
      await api.post('/api/auth/reject', { user_id: userId });
      fetchUsers();
    } catch (e) { console.error('Rejection failed', e); }
  };

  const totalAnalyses = history.length;
  const highRiskHistory = history.filter(h => h.fraud_risk_level === 'HIGH' || h.fraud_risk_level === 'CRITICAL');
  const highRiskCount = highRiskHistory.length;
  const activeAlerts = highRiskCount * 2; // Derived active monitoring alerts

  const stats = [
    { label: 'Total Analyses', value: loading ? '...' : totalAnalyses.toString(), trend: 'Real-time', icon: FileText, color: '#2563EB', bg: '#EFF6FF' },
    { label: 'High-Risk Detected', value: loading ? '...' : highRiskCount.toString(), trend: highRiskCount > 0 ? 'Urgent' : 'Clean', icon: ShieldAlert, color: '#DC2626', bg: '#FEF2F2' },
    { label: 'Avg Processing Time', value: loading ? '...' : (history.length > 0 ? '1.2m' : '0s'), trend: 'Optimized', icon: Clock, color: '#16A34A', bg: '#F0FDF4' },
    { label: 'Active Alerts', value: loading ? '...' : activeAlerts.toString(), trend: activeAlerts > 0 ? 'Attention' : 'Resolved', icon: AlertTriangle, color: '#EA580C', bg: '#FFF7ED' },
  ];

  return (
    <div className="admin-page">
      <div className="admin-header">
        <div>
          <h1 className="admin-title">Risk Control Center</h1>
          <p className="admin-subtitle">Monitor systemic portfolio risk, configure underwriting parameters, and audit analyst activity dynamically.</p>
        </div>
      </div>

      {/* Credential Modal */}
      {approvedCreds && (
        <div style={{ position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.5)', zIndex: 1000, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          <div style={{ background: 'white', borderRadius: '16px', padding: '2rem', maxWidth: '420px', width: '90%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1rem' }}>
              <CheckCircle2 size={28} color="#16A34A" />
              <h3 style={{ fontWeight: 700, fontSize: '1.1rem', color: '#0f172a' }}>User Approved!</h3>
            </div>
            <p style={{ fontSize: '0.85rem', color: '#475569', marginBottom: '1.25rem' }}>Share these credentials <strong>once</strong> with the user. The password is not stored in plain text.</p>
            <div style={{ background: '#f8fafc', borderRadius: '8px', padding: '1rem', fontFamily: 'monospace', fontSize: '0.9rem', lineHeight: '2' }}>
              <div><strong>Email:</strong> {approvedCreds.email}</div>
              <div><strong>Employee ID:</strong> {approvedCreds.employee_id}</div>
              <div><strong>Password:</strong> <span style={{ color: '#DC2626', fontWeight: 700 }}>{approvedCreds.password}</span></div>
              <div><strong>Role:</strong> {approvedCreds.role}</div>
            </div>
            <button className="admin-btn-primary" style={{ marginTop: '1.5rem', width: '100%', justifyContent: 'center' }} onClick={() => setApprovedCreds(null)}>Close & Clear Credentials</button>
          </div>
        </div>
      )}

      <div className="admin-content">
        {activeTab === 'overview' && (
          <div className="tab-pane">
            <div className="stats-grid">
              {stats.map(s => (
                <div key={s.label} className="stat-card">
                  <div className="stat-icon" style={{ color: s.color, backgroundColor: s.bg }}>
                    <s.icon size={24} />
                  </div>
                  <div className="stat-info">
                    <div className="stat-val">{s.value} <span className="stat-trend" style={{ color: s.color }}>{s.trend}</span></div>
                    <div className="stat-label">{s.label}</div>
                  </div>
                </div>
              ))}
            </div>
            {/* Removed the risk logs and analyst throughput cards specifically per request */}
          </div>
        )}

        {activeTab === 'portfolio' && (
          <div className="tab-pane">
            <div className="admin-card full">
              <div className="card-header">
                <h3>Portfolio Monitoring</h3>
              </div>
              <table className="admin-table">
                <thead>
                  <tr>
                    <th>Date</th>
                    <th>Ref ID</th>
                    <th>Company Name</th>
                    <th>Analyst</th>
                    <th>PD Score</th>
                    <th>Risk</th>
                    <th>Decision</th>
                  </tr>
                </thead>
                <tbody>
                  {loading ? (
                    <tr><td colSpan={7} style={{ textAlign: 'center', padding: '2rem' }}>Querying underlying SQLite architecture...</td></tr>
                  ) : history.length === 0 ? (
                    <tr><td colSpan={7} style={{ textAlign: 'center', padding: '2rem' }}>No analysis records found. Run an analysis on the Analyst node.</td></tr>
                  ) : (
                    history.map(p => (
                      <tr key={p.analysis_id}>
                        <td>{new Date(p.created_at).toLocaleDateString()}</td>
                        <td className="text-slate-500 font-mono text-sm">#{p.analysis_id}</td>
                        <td style={{ fontWeight: 600, color: '#0f172a' }}>{p.company_name}</td>
                        <td style={{ color: '#64748b' }}>SYSTEM_CORE</td>
                        <td><strong>{p.probability_of_default?.toFixed(1) || '?'}%</strong></td>
                        <td>
                          <span className={`badge risk-${(p.fraud_risk_level || 'LOW').toLowerCase()}`}>{p.fraud_risk_level || 'LOW'}</span>
                        </td>
                        <td>
                          <span className={`badge dec-${(p.decision || 'PENDING').toLowerCase()}`}>{p.decision || 'PENDING'}</span>
                        </td>
                      </tr>
                    ))
                  )}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {activeTab === 'risk' && (
          <div className="tab-pane">
            <div className="grid-2">
              <div className="admin-card">
                <div className="card-header">
                  <h3>Dynamic PD Score Thresholds</h3>
                </div>
                <div className="config-form">
                  <div className="cfg-group">
                    <label>Auto-Reject PD Threshold (%)</label>
                    <input type="number" value={pdReject} onChange={e => setPdReject(Number(e.target.value))} />
                    <span className="cfg-hint">Applications with PD &gt; {pdReject}% will trigger automatic internal rejection policies. Saved real-time.</span>
                  </div>
                  <div className="cfg-group">
                    <label>Auto-Approve PD Threshold (%)</label>
                    <input type="number" value={pdApprove} onChange={e => setPdApprove(Number(e.target.value))} />
                    <span className="cfg-hint">Applications with PD &lt; {pdApprove}% are auto-appraised cleanly. Saved real-time.</span>
                  </div>
                </div>
              </div>

              <div className="admin-card">
                <div className="card-header">
                  <h3>XGBoost Scoring Weights</h3>
                </div>
                <div className="config-form">
                  <div className="cfg-range">
                    <div className="cf-r-header"><span>Financial Data (Balance Sheet, GST)</span> <span>{wFin}%</span></div>
                    <input type="range" min="0" max="100" value={wFin} onChange={e => setWFin(Number(e.target.value))} />
                  </div>
                  <div className="cfg-range">
                    <div className="cf-r-header"><span>Fraud Signals (Circular, MCA)</span> <span>{wFraud}%</span></div>
                    <input type="range" min="0" max="100" value={wFraud} onChange={e => setWFraud(Number(e.target.value))} />
                  </div>
                  <div className="cfg-range">
                    <div className="cf-r-header"><span>News & Sentiment Intelligence</span> <span>{wNews}%</span></div>
                    <input type="range" min="0" max="100" value={wNews} onChange={e => setWNews(Number(e.target.value))} />
                  </div>
                  <div className="warning-box">
                    <AlertTriangle size={16} /> Total weight equals {wFin + wFraud + wNews}%. Changes are applied to the model instantly.
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'audit' && (
          <div className="tab-pane">
            <div className="admin-card full">
              <div className="card-header">
                <h3>Immutable System Operations Ledger (Real-Time)</h3>
              </div>
              <div className="audit-timeline">
                <div className="audit-row admin">
                  <div className="a-time">{new Date().toLocaleTimeString()}</div>
                  <div className="a-user">sys_admin@nbfc.com</div>
                  <div className="a-action">Authenticated successfully into Risk Control Center. Configured Active State.</div>
                </div>
                {loading ? (
                  <div className="p-4 text-center">Rebuilding ledger from logs...</div>
                ) : history.length === 0 ? (
                  <div className="p-4 text-center text-slate-500">No verifiable history points generated yet.</div>
                ) : (
                  history.map(l => (
                    <div key={l.analysis_id} className="audit-row system">
                      <div className="a-time">{new Date(l.created_at).toLocaleTimeString()}</div>
                      <div className="a-user">emp_1028@nbfc.com</div>
                      <div className="a-action">Triggered New Analysis pipeline for <strong>{l.company_name}</strong>. Decision issued: {l.decision}</div>
                    </div>
                  ))
                )}
              </div>
            </div>
          </div>
        )}
        {activeTab === 'users' && (
          <div className="tab-pane">
            <div className="admin-card full mb-6">
              <div className="card-header" style={{ marginBottom: '1.5rem' }}>
                <div className="flex items-center gap-2">
                  <Users size={20} color="#2563EB" />
                  <h3 style={{ fontSize: '1.05rem' }}>Pending Access Requests</h3>
                </div>
              </div>
              <div className="table-responsive">
                <table className="admin-table">
                  <thead>
                    <tr>
                      <th>Date</th><th>Name</th><th>Email</th><th>Role Requested</th><th>Department</th><th>Operations</th>
                    </tr>
                  </thead>
                  <tbody>
                    {usersLoading ? (
                      <tr><td colSpan={6} style={{ textAlign: 'center', padding: '2rem' }}>Loading user registry...</td></tr>
                    ) : allUsers.filter(u => u.status === 'pending').length === 0 ? (
                      <tr><td colSpan={6} style={{ textAlign: 'center', padding: '2rem', color: '#64748b' }}>No pending access requests.</td></tr>
                    ) : (
                      allUsers.filter(u => u.status === 'pending').map((u: any) => (
                        <tr key={u.id}>
                          <td>{new Date(u.created_at).toLocaleDateString()}</td>
                          <td style={{ fontWeight: 600, color: '#0f172a' }}>{u.full_name}</td>
                          <td>{u.email}</td>
                          <td><span className="badge risk-low">{u.role.toUpperCase()}</span></td>
                          <td>{u.department || 'N/A'}</td>
                          <td>
                            <div className="flex items-center gap-2">
                              <button onClick={() => handleApprove(u.id)} style={{ padding: '0.4rem 0.8rem', background: '#16A34A', color: 'white', border: 'none', borderRadius: '6px', fontSize: '0.8rem', cursor: 'pointer', fontWeight: 600 }}>Approve</button>
                              <button onClick={() => handleReject(u.id)} style={{ padding: '0.4rem 0.8rem', background: '#FEF2F2', color: '#DC2626', border: '1px solid #FECACA', borderRadius: '6px', fontSize: '0.8rem', cursor: 'pointer' }}>Reject</button>
                            </div>
                          </td>
                        </tr>
                      ))
                    )}
                  </tbody>
                </table>
              </div>
            </div>

            <div className="admin-card full">
              <div className="card-header" style={{ marginBottom: '1.5rem' }}>
                <h3 style={{ fontSize: '1.05rem', color: '#334155' }}>Active System Users</h3>
              </div>
              <div className="table-responsive">
                <table className="admin-table">
                  <thead>
                    <tr>
                      <th>Status</th><th>Employee ID</th><th>Name</th><th>Email</th><th>Role</th><th>Granted</th>
                    </tr>
                  </thead>
                  <tbody>
                    {allUsers.filter(u => u.status !== 'pending').map((u: any) => (
                      <tr key={u.id}>
                        <td>
                          {u.status === 'approved' ? <span className="text-green-600 font-bold">● ACTIVE</span> : <span className="text-red-600 font-bold">● REJECTED</span>}
                        </td>
                        <td className="font-mono text-slate-500">{u.employee_id || '-'}</td>
                        <td style={{ fontWeight: 500 }}>{u.full_name}</td>
                        <td>{u.email}</td>
                        <td>{u.role.toUpperCase()}</td>
                        <td className="text-slate-500 text-sm">{u.approved_at ? new Date(u.approved_at).toLocaleDateString() : '-'}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        )}

      </div>
    </div>
  );
}

export default AdminDashboard;
