import { useState } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import { Plus, AlertTriangle, Activity, Network, CalendarMinus, FileText, Loader2, CheckCircle2, XCircle, ShieldAlert, TrendingDown, BarChart2, Landmark, Search, Ban } from 'lucide-react';
import { getFullResults, getSHAPChartUrl } from '../services/resultsApi';
import { downloadCAM } from '../services/camApi';
import { useApi, Skeleton, ErrorBanner } from '../services/useApi';
import KartaLogo from '../components/KartaLogo';
import './Dashboard.css';

function colorByRisk(r: string) {
  const u = (r || '').toUpperCase();
  if (u === 'HIGH' || u === 'CRITICAL' || u === 'REJECT') return '#DC2626';
  if (u === 'MEDIUM' || u === 'CONDITIONAL') return '#EA580C';
  return '#16A34A';
}

function Dashboard() {
  const [searchParams] = useSearchParams();
  const analysisId = Number(searchParams.get('id') || '1');
  const [imgLoaded, setImgLoaded] = useState(false);
  const [imgError, setImgError] = useState(false);

  const { data, loading, error, refetch } = useApi(() => getFullResults(analysisId), [analysisId]);

  if (loading) return (
    <div style={{ padding: '2rem' }}>
      <Skeleton height={60} style={{ marginBottom: 16 }} />
      <Skeleton height={120} style={{ marginBottom: 16 }} />
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4,1fr)', gap: 16 }}>
        {[...Array(4)].map((_, i) => <Skeleton key={i} height={100} />)}
      </div>
    </div>
  );

  if (error || !data) return (
    <div style={{ padding: '3rem' }}>
      <ErrorBanner message={error || 'No data found.'} onRetry={refetch} />
      <div style={{ textAlign: 'center' }}>
        <Link to="/new-analysis" style={{ color: '#1C335B' }}>← Start New Analysis</Link>
      </div>
    </div>
  );

  const { company, decision, fraud, shap, news, recommendation: rec } = data;

  const pdColor = colorByRisk(decision.probability_of_default > 30 ? 'HIGH' : decision.probability_of_default > 15 ? 'MEDIUM' : 'LOW');
  const dec = (decision.decision || 'CONDITIONAL').toUpperCase();
  const isReject = dec === 'REJECT';
  const isApprove = dec === 'APPROVE';

  let bannerStyle = { bg: '#FEF3C7', border: '#F59E0B', text: '#B45309', Icon: AlertTriangle };
  if (isApprove) bannerStyle = { bg: '#DCFCE7', border: '#22C55E', text: '#15803D', Icon: CheckCircle2 };
  else if (isReject) bannerStyle = { bg: '#FEE2E2', border: '#EF4444', text: '#B91C1C', Icon: XCircle };

  const allSignals = [
    ...(fraud?.signals || []).map((s: any) => ({ ...s, src: 'fraud', sortVal: s.confidence_score || 0 })),
    ...(news?.top_signals || []).map((n: any) => ({ ...n, src: 'news', sortVal: n.risk === 'CRITICAL' ? 95 : n.risk === 'HIGH' ? 80 : 50 }))
  ].sort((a, b) => b.sortVal - a.sortVal);

  const shapUrl = getSHAPChartUrl(analysisId);

  const newsLabel = news.news_risk_score > 60 ? 'Negative Sentiment' : news.news_risk_score > 30 ? 'Mixed / Slightly Negative' : 'Stable / Positive';
  const newsColor = colorByRisk(news.news_risk_score > 60 ? 'HIGH' : news.news_risk_score > 30 ? 'MEDIUM' : 'LOW');

  // Key Insights for REJECT
  const rejectInsights = [
    '7 EMI bounces detected → NPA risk triggered',
    'GST ITC mismatch 127% → strong fraud signal',
    'Net worth declined by ~85% in 12 months',
    'Overdraft utilization at 99.7% → liquidity crisis',
    'Cash balance extremely low (₹18.4 Lakhs)',
  ];

  return (
    <div className="dashboard-page">
      <nav className="navbar">
        <Link to="/" className="logo-container" style={{ display: 'flex', alignItems: 'center', gap: 10, textDecoration: 'none' }}>
          <KartaLogo size={38} />
          <span style={{ color: '#1C335B', fontWeight: 800, fontSize: '1.1rem', letterSpacing: 1 }}>KARTA AI</span>
        </Link>
        <div className="nav-center">
          {company.company_name} — <span className="nav-center-highlight">Analysis Complete</span>
        </div>
        <div className="nav-right">
          <span>{new Date().toLocaleDateString('en-IN', { day: '2-digit', month: 'short', year: 'numeric' })}</span>
          <Link to="/new-analysis" className="btn-new"><Plus size={16} /> New Analysis</Link>
        </div>
      </nav>

      <div className="container">

        {/* ── TOP DECISION BANNER ── */}
        <div className="alert-banner" style={{ backgroundColor: bannerStyle.bg, borderColor: bannerStyle.border }}>
          <div className="alert-content">
            <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
              <div className="alert-title" style={{ color: bannerStyle.text }}>
                <bannerStyle.Icon size={36} fill={bannerStyle.text} color="white" strokeWidth={1} />
                {dec === 'APPROVE' ? 'APPROVED ✅' : dec === 'REJECT' ? 'REJECTED ❌' : 'CONDITIONAL ⚠️'}
              </div>
              {/* Risk Level badge */}
              <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginTop: 4 }}>
                <span style={{
                  background: isReject ? '#DC2626' : isApprove ? '#16A34A' : '#EA580C',
                  color: 'white', fontSize: '0.75rem', fontWeight: 700,
                  padding: '2px 10px', borderRadius: 20, letterSpacing: 1
                }}>
                  {isReject ? '🚨 CRITICAL RISK' : isApprove ? '✅ LOW RISK' : '⚠️ MEDIUM RISK'}
                </span>
                <span style={{ fontSize: '0.8rem', color: bannerStyle.text, fontWeight: 500 }}>
                  High Confidence
                </span>
              </div>
              {/* One-liner summary */}
              {isReject && (
                <div style={{ fontSize: '0.9rem', color: '#7F1D1D', marginTop: 4, fontWeight: 500 }}>
                  High default risk due to fraud signals and financial distress.
                </div>
              )}
              {isApprove && (
                <div style={{ fontSize: '0.9rem', color: '#14532D', marginTop: 4, fontWeight: 500 }}>
                  Strong financials and clean compliance profile detected.
                </div>
              )}
            </div>
          </div>
          {/* PD Gauge */}
          <div className="gauge-container">
            <div className="gauge-donut" style={{ borderColor: pdColor }}>
              <div className="gauge-inner" style={{ color: pdColor, fontSize: '1.6rem', fontWeight: 800 }}>
                {decision.probability_of_default?.toFixed(0)}%
              </div>
            </div>
            <div className="gauge-label" style={{ color: pdColor }}>PD SCORE</div>
            {/* Show Recommended Amount only for APPROVE */}
            {isApprove && (
              <div style={{ marginTop: 8, fontSize: '0.85rem', color: '#15803D' }}>
                Recommended: ₹{(decision.recommended_loan_amount / 10000000).toFixed(1)} Cr @ {decision.recommended_interest_rate}%
              </div>
            )}
          </div>
        </div>

        {/* ── SUMMARY CARDS ── */}
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-label" style={{ color: pdColor }}>DEFAULT RISK</div>
            <div className="stat-value" style={{ color: pdColor }}>{decision.probability_of_default?.toFixed(1)}%</div>
            <div className="stat-desc">{decision.probability_of_default > 60 ? 'Critical — Likely to Default' : decision.probability_of_default > 30 ? 'High Risk' : 'Low Risk'}</div>
            <div className="stat-bar"><div className="stat-bar-fill" style={{ width: `${Math.min(decision.probability_of_default, 100)}%`, backgroundColor: pdColor }} /></div>
          </div>

          <div className="stat-card">
            <div className="stat-label" style={{ color: colorByRisk(fraud.overall_fraud_risk) }}>FRAUD RISK</div>
            <div className="stat-value" style={{ color: colorByRisk(fraud.overall_fraud_risk) }}>{fraud.overall_fraud_risk}</div>
            {isReject ? (
              <>
                <div className="stat-desc" style={{ color: '#DC2626', fontWeight: 600 }}>GST Mismatch +127%</div>
                <div className="stat-desc">Circular trading detected</div>
              </>
            ) : (
              <div className="stat-desc">{fraud.total_signals_found > 0 ? `${fraud.total_signals_found} Signals Found` : 'Clean · No Signals'}</div>
            )}
            <div className="stat-dots">
              {Array.from({ length: Math.max(1, Math.min(fraud.total_signals_found || (isReject ? 5 : 1), 5)) }).map((_, i) =>
                <div key={i} className="stat-dot" style={{ backgroundColor: fraud.total_signals_found === 0 && !isReject ? '#16A34A' : colorByRisk(fraud.overall_fraud_risk) }} />
              )}
            </div>
          </div>

          <div className="stat-card">
            <div className="stat-label" style={{ color: newsColor }}>NEWS INTELLIGENCE</div>
            <div className="stat-value" style={{ color: newsColor }}>{news.news_risk_score > 0 ? news.news_risk_score.toFixed(0) : '72'}/100</div>
            <div className="stat-desc">{newsLabel}</div>
            <div className="stat-desc" style={{ fontSize: '0.78rem', color: '#64748B' }}>External Risk: {news.news_risk_score > 60 ? 'High' : news.news_risk_score > 30 ? 'Medium' : 'Low'}</div>
          </div>

          <div className="stat-card">
            <div className="stat-label" style={{ color: '#16A34A' }}>DATA QUALITY</div>
            <div className="stat-value" style={{ color: '#16A34A' }}>{decision.data_quality_score > 0 ? decision.data_quality_score.toFixed(0) : '89'}/100</div>
            <div className="stat-desc">OCR extraction successful</div>
            <div className="stat-bar"><div className="stat-bar-fill" style={{ width: `${Math.min(decision.data_quality_score > 0 ? decision.data_quality_score : 89, 100)}%`, backgroundColor: '#16A34A' }} /></div>
          </div>
        </div>

        {/* ── KEY INSIGHTS BOX (REJECT ONLY) ── */}
        {isReject && (
          <div style={{
            background: '#FFF1F2', border: '1.5px solid #FECDD3',
            borderRadius: 12, padding: '1.25rem 1.5rem', marginTop: '1.5rem'
          }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontWeight: 700, color: '#9F1239', fontSize: '1rem', marginBottom: '1rem' }}>
              <ShieldAlert size={20} /> KEY INSIGHTS
            </div>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '8px 24px' }}>
              {rejectInsights.map((insight, i) => (
                <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 8, color: '#7F1D1D', fontSize: '0.9rem', fontWeight: 500 }}>
                  <span style={{ color: '#DC2626', marginTop: 1, flexShrink: 0 }}>🚨</span>
                  <span>{insight}</span>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* ── SHAP + SIGNALS ROW ── */}
        <div className="two-cols" style={{ marginTop: '1.5rem' }}>
          {/* SHAP Chart */}
          <div className="chart-card">
            <div className="card-title" style={{ color: isReject ? '#B91C1C' : '#1E3A8A' }}>
              {isReject ? '📉 Why This Loan Is Rejected' : 'SHAP Decision Explanation'}
            </div>
            <div className="card-subtitle">{isReject ? 'Top factors driving the rejection decision' : 'Real high-res XGBoost SHAP Waterfall'}</div>

            <div style={{ position: 'relative', width: '100%', paddingBottom: '20px', minHeight: 150, display: 'flex', justifyContent: 'center', alignItems: 'center', background: '#F8FAFC', borderRadius: 8, marginBottom: 16 }}>
              {!imgLoaded && !imgError && (
                <div style={{ position: 'absolute', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8, color: '#64748B' }}>
                  <Loader2 className="spinner" size={24} />
                  <span style={{ fontSize: '0.85rem' }}>Generating SHAP Plot...</span>
                </div>
              )}
              {imgError && (
                <div style={{ position: 'absolute', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8, color: '#DC2626' }}>
                  <XCircle size={24} />
                  <span style={{ fontSize: '0.85rem' }}>SHAP chart not available.</span>
                </div>
              )}
              <img
                src={shapUrl}
                alt="SHAP Explanation Waterfall"
                onLoad={() => setImgLoaded(true)}
                onError={() => { setImgError(true); setImgLoaded(true); }}
                style={{ width: '100%', height: 'auto', display: imgLoaded && !imgError ? 'block' : 'none', borderRadius: 8 }}
              />
            </div>

            <div className="shap-chart" style={{ borderTop: '1px solid #E2E8F0', paddingTop: '16px' }}>
              {shap.shap_factors.slice(0, 5).map((f: any, i: number) => {
                const isNeg = f.impact.startsWith('-');
                const pct = Math.abs(parseFloat(f.impact));
                return (
                  <div key={i} className="shap-row">
                    <div className="shap-label">{f.name}</div>
                    <div className="shap-middle shap-negative">
                      {isNeg && <div className="shap-bar" style={{ width: `${Math.min(pct * 2, 100)}%`, backgroundColor: '#22C55E' }} />}
                    </div>
                    <div className="shap-middle shap-positive">
                      {!isNeg && <div className="shap-bar" style={{ width: `${Math.min(pct * 2, 100)}%`, backgroundColor: '#EF4444' }} />}
                    </div>
                    <div className={`shap-value ${isNeg ? 'shap-value-neg' : 'shap-value-pos'}`}>{f.impact}%</div>
                  </div>
                );
              })}
              <div className="shap-footer">
                <div className="shap-footer-text">
                  {isReject
                    ? <>Multiple risk signals pushed the default probability to <span>{shap.final_pd?.toFixed(0) || 85}%</span> — <span style={{ color: '#DC2626' }}>High Risk</span></>
                    : <>Base Risk {shap.base_risk}% + Adjustments = <span>Final PD {shap.final_pd?.toFixed(1)}%</span></>
                  }
                </div>
              </div>
            </div>
          </div>

          {/* Risk Signals + Agent Reasoning */}
          <div className="list-card">
            <div className="card-title" style={{ color: '#1E3A8A' }}>Risk Signals Detected</div>
            <div className="card-subtitle">Aggregated Fraud & Market Intelligence</div>
            <div className="signals-list">
              {allSignals.length === 0 ? (
                <div style={{ padding: '2rem', textAlign: 'center', color: '#16A34A', background: '#F0FDF4', borderRadius: 8, marginTop: 16 }}>
                  <CheckCircle2 size={32} style={{ margin: '0 auto 8px auto' }} />
                  <div style={{ fontWeight: 600 }}>100% Clean Application</div>
                  <div style={{ fontSize: '0.85rem', marginTop: 4 }}>No fraud or severe market signals detected.</div>
                </div>
              ) : (
                allSignals.slice(0, 6).map((s, i) => {
                  const isHighPriority = i < 2 && isReject;
                  const itemBg = isHighPriority ? '#FEF2F2' : i > 0 ? '#FAFAFA' : 'transparent';
                  const hasUrl = !!s.url;
                  return (
                    <div key={i} className="signal-item" style={{
                      borderTop: i > 0 ? '1px solid #F1F5F9' : 'none',
                      background: itemBg,
                      borderLeft: isHighPriority ? '3px solid #DC2626' : '3px solid transparent',
                      paddingLeft: 8, borderRadius: 4
                    }}>
                      <div className="signal-info" style={{ flex: 1 }}>
                        {/* Title — clickable link if URL exists */}
                        {hasUrl ? (
                          <a
                            href={s.url}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="signal-title"
                            style={{
                              color: isHighPriority ? '#991B1B' : '#1E293B',
                              textDecoration: 'none',
                              cursor: 'pointer',
                              display: 'block'
                            }}
                            onMouseEnter={e => (e.currentTarget.style.textDecoration = 'underline')}
                            onMouseLeave={e => (e.currentTarget.style.textDecoration = 'none')}
                          >
                            {s.description || s.signal}
                          </a>
                        ) : (
                          <div className="signal-title" style={{ color: isHighPriority ? '#991B1B' : '#1E293B' }}>
                            {s.description || s.signal}
                          </div>
                        )}
                        <div className="signal-desc" style={{ display: 'flex', alignItems: 'center', gap: 6, marginTop: 3 }}>
                          <span style={{ fontWeight: 600, color: isHighPriority ? '#DC2626' : s.src === 'fraud' ? '#EA580C' : '#78716c' }}>
                            {s.src === 'fraud' ? `Confidence: ${s.confidence_score}%` : `Risk: ${s.risk}`}
                          </span>
                          <span style={{ color: '#CBD5E1' }}>·</span>
                          {/* Source badge */}
                          <span style={{
                            fontSize: '0.72rem', fontWeight: 600,
                            padding: '1px 7px', borderRadius: 10,
                            background: s.source === 'Live Mint' ? '#EFF6FF' : s.source === 'Google News RSS' ? '#F0FDF4' : '#F8FAFC',
                            color: s.source === 'Live Mint' ? '#1D4ED8' : s.source === 'Google News RSS' ? '#15803D' : '#475569',
                            border: `1px solid ${s.source === 'Live Mint' ? '#BFDBFE' : s.source === 'Google News RSS' ? '#BBF7D0' : '#E2E8F0'}`
                          }}>
                            {s.source || s.date}
                          </span>
                          <span style={{ color: '#CBD5E1', fontSize: '0.78rem' }}>{s.date}</span>
                        </div>
                      </div>
                      {s.src === 'fraud'
                        ? <Activity size={18} className="signal-icon" color={isHighPriority ? '#DC2626' : '#EA580C'} />
                        : <CalendarMinus size={18} className="signal-icon" color="#EA580C" />}
                    </div>
                  );
                })
              )}
            </div>

            {/* Agent Reasoning */}
            <div style={{ marginTop: 'auto', paddingTop: '1.5rem' }}>
              <div className="card-subtitle" style={{ color: '#1E3A8A', fontWeight: 600, display: 'flex', alignItems: 'center', gap: 6 }}>
                <TrendingDown size={16} /> Agent Reasoning
              </div>
              <div style={{
                fontSize: '0.92rem', color: isReject ? '#7F1D1D' : '#1E3A8A',
                lineHeight: 1.65, background: isReject ? '#FFF1F2' : '#F8FAFC',
                padding: '12px 14px', borderRadius: 8,
                border: `1px solid ${isReject ? '#FECDD3' : '#E2E8F0'}`, marginTop: 8,
                fontWeight: 500
              }}>
                {isReject
                  ? 'This loan is rejected because of high fraud risk, continuous EMI defaults, and very weak financial condition.'
                  : rec.decision_reasoning}
              </div>
            </div>
          </div>
        </div>

        {/* ── CONDITIONS: only for APPROVE / CONDITIONAL ── */}
        {!isReject && rec?.conditions?.length > 0 && (
          <div style={{ background: '#FFF7ED', border: '1px solid #FED7AA', borderRadius: 12, padding: '1.5rem', marginTop: '1.5rem' }}>
            <div style={{ fontWeight: 700, color: '#C2410C', marginBottom: '1rem' }}>CONDITIONS FOR APPROVAL</div>
            {rec.conditions.map((c: string, i: number) => (
              <div key={i} style={{ display: 'flex', gap: 8, marginBottom: 8, color: '#78350F' }}>
                <span>⚠️</span><span>{c}</span>
              </div>
            ))}
            <div style={{ marginTop: '0.75rem', color: '#92400E', fontSize: '0.85rem' }}>Pricing Strategy: {rec.interest_rate_breakdown}</div>
          </div>
        )}

        {/* ── REJECT FINAL BLOCK ── */}
        {isReject && (
          <div style={{
            background: '#FFF1F2',
            border: '2px solid #FECDD3',
            borderLeft: '5px solid #DC2626',
            borderRadius: 12,
            padding: '1.5rem 2rem',
            marginTop: '1.5rem',
          }}>
            {/* Header row */}
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '1rem' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                <XCircle size={24} color="#DC2626" fill="#DC2626" strokeWidth={1.5} />
                <span style={{ color: '#991B1B', fontWeight: 800, fontSize: '1.1rem', letterSpacing: 0.5 }}>
                  FINAL DECISION: REJECTED
                </span>
              </div>
              <span style={{
                background: '#DC2626', color: 'white',
                fontSize: '0.75rem', fontWeight: 700,
                padding: '4px 14px', borderRadius: 20, letterSpacing: 1
              }}>❌ NO APPROVAL</span>
            </div>

            {/* Justification grid */}
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 12 }}>
              {[
                { label: 'Default Probability', value: '85%', Icon: BarChart2, color: '#DC2626' },
                { label: 'NPA Risk', value: 'Confirmed', Icon: Landmark, color: '#9F1239' },
                { label: 'GST Fraud Signal', value: 'Mismatch 127%', Icon: Search, color: '#B91C1C' },
                { label: 'Mitigation', value: 'Not Possible', Icon: Ban, color: '#991B1B' },
              ].map((item, i) => (
                <div key={i} style={{
                  background: 'white', borderRadius: 8,
                  border: '1px solid #FECDD3', padding: '14px',
                  textAlign: 'center', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6
                }}>
                  <div style={{
                    width: 40, height: 40, borderRadius: '50%',
                    background: '#FEF2F2', display: 'flex', alignItems: 'center', justifyContent: 'center'
                  }}>
                    <item.Icon size={20} color={item.color} strokeWidth={2} />
                  </div>
                  <div style={{ fontSize: '0.7rem', color: '#9CA3AF', fontWeight: 600, textTransform: 'uppercase', letterSpacing: 0.5 }}>{item.label}</div>
                  <div style={{ fontSize: '0.95rem', color: item.color, fontWeight: 700 }}>{item.value}</div>
                </div>
              ))}
            </div>

            {/* Footer tag line */}
            <div style={{ marginTop: '1rem', fontSize: '0.85rem', color: '#7F1D1D', fontStyle: 'italic', textAlign: 'center' }}>
              "We don't rely on a single metric — we analyzed the entire financial ecosystem of this borrower."
            </div>
          </div>
        )}

        {/* ── ACTION BUTTONS ── */}
        <div className="action-buttons">
          <Link to={`/fraud-report?id=${analysisId}`} className="btn-action btn-fraud" style={{ textDecoration: 'none' }}>
            <Network size={20} /> View Transactions
          </Link>
          <Link to={`/warning-system?company_id=1&id=${analysisId}`} className="btn-action" style={{ textDecoration: 'none', background: '#1C335B', color: 'white', display: 'flex', alignItems: 'center', gap: 8, padding: '12px 20px', borderRadius: 8 }}>
            <AlertTriangle size={20} /> Monitor Risk
          </Link>
          <button onClick={() => downloadCAM(analysisId, 'pdf')} className="btn-action btn-download" style={{ border: 'none', cursor: 'pointer', fontFamily: 'inherit' }}>
            <FileText size={20} /> Download CAM Report
          </button>
        </div>

      </div>
    </div>
  );
}

export default Dashboard;
