import { Shield, TrendingUp, ArrowRight, FileText, Search, Brain, BarChart3, AlertTriangle, CheckCircle, Lock, Globe, ChevronRight, FileSpreadsheet, Rocket, Eye, BrainCircuit, PieChart, Server } from 'lucide-react';
import { Link } from 'react-router-dom';
import './Home.css';

function Home() {
  return (
    <div className="home-page">
      {/* ── Navbar ──────────────────────────────────────────── */}
      <nav className="hp-navbar">
        <div className="hp-nav-inner">
          <Link to="/" className="hp-logo">
            <div className="hp-logo-mark">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="white"><polygon points="12,2 22,20 2,20"/></svg>
            </div>
            <span>KARTA</span>
          </Link>

          <div className="hp-nav-links">
            <a href="#features">Features</a>
            <a href="#how-it-works">How It Works</a>
            <a href="#technology">Technology</a>
            <a href="#compliance">Compliance</a>
          </div>

          <div className="hp-nav-actions">
            <Link to="/login" className="hp-btn-ghost">Sign In</Link>
            <Link to="/register" className="hp-btn-solid">Request Access <ArrowRight size={14} /></Link>
          </div>
        </div>
      </nav>

      {/* ── Hero ────────────────────────────────────────────── */}
      <section className="hp-hero">
        <div className="hp-hero-glow" />
        <div className="hp-hero-inner">
          <div className="hp-hero-badge">
            <Shield size={14} />
            INDIA'S FIRST RBI-COMPLIANT AI CREDIT INTELLIGENCE PLATFORM
          </div>

          <h1 className="hp-hero-title">
            Credit Decisions at<br/>
            <span className="hp-gradient-text">Machine Speed.</span><br/>
            Human Precision.
          </h1>

          <p className="hp-hero-sub">
            KARTA automates the entire credit appraisal lifecycle — from document ingestion
            and fraud detection to risk scoring and CAM generation — reducing turnaround
            from <strong>5 days to under few minutes</strong>.
          </p>

          <div className="hp-hero-actions">
            <Link to="/login" className="hp-btn-primary-lg">
              Access Platform <ArrowRight size={16} />
            </Link>
            <Link to="/register" className="hp-btn-outline-lg">
              Request Enterprise Access
            </Link>
          </div>

          <div className="hp-hero-trust">
            <span>Trusted by leading NBFCs</span>
            <div className="hp-trust-divider" />
            <div className="hp-trust-items">
              <div className="hp-trust-item"><Lock size={14} /> SOC 2 Compliant</div>
              <div className="hp-trust-item"><Shield size={14} /> RBI Guidelines</div>
              <div className="hp-trust-item"><Globe size={14} /> AES-256 Encrypted</div>
            </div>
          </div>
        </div>

        {/* Floating dashboard mockup */}
        <div className="hp-hero-visual">
          <div className="hp-mockup">
            <div className="hp-mockup-toolbar">
              <div className="hp-dot red" /><div className="hp-dot yellow" /><div className="hp-dot green" />
              <span className="hp-mockup-url">app.karta.ai/dashboard</span>
            </div>
            <div className="hp-mockup-body">
              <div className="hp-mock-sidebar">
                <div className="hp-mock-sbar-item active" /><div className="hp-mock-sbar-item" /><div className="hp-mock-sbar-item" /><div className="hp-mock-sbar-item" />
              </div>
              <div className="hp-mock-content">
                <div className="hp-mock-row">
                  <div className="hp-mock-stat-card c1"><div className="hp-mock-stat-val" /><div className="hp-mock-stat-lbl" /></div>
                  <div className="hp-mock-stat-card c2"><div className="hp-mock-stat-val" /><div className="hp-mock-stat-lbl" /></div>
                  <div className="hp-mock-stat-card c3"><div className="hp-mock-stat-val" /><div className="hp-mock-stat-lbl" /></div>
                </div>
                <div className="hp-mock-chart" />
                <div className="hp-mock-table">
                  <div className="hp-mock-trow" /><div className="hp-mock-trow" /><div className="hp-mock-trow" />
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ── Metrics Ribbon ──────────────────────────────────── */}
      <section className="hp-metrics">
        <div className="hp-metrics-inner">
          <div className="hp-metric">
            <div className="hp-metric-val">2 hrs</div>
            <div className="hp-metric-label">CAM Generation<br/><span>vs 5 days manual</span></div>
          </div>
          <div className="hp-metric-sep" />
          <div className="hp-metric">
            <div className="hp-metric-val">94%+</div>
            <div className="hp-metric-label">Fraud Detection<br/><span>accuracy rate</span></div>
          </div>
          <div className="hp-metric-sep" />
          <div className="hp-metric">
            <div className="hp-metric-val">20%+</div>
            <div className="hp-metric-label">Better Default<br/><span>prediction via RAG</span></div>
          </div>
          <div className="hp-metric-sep" />
          <div className="hp-metric">
            <div className="hp-metric-val">99.9%</div>
            <div className="hp-metric-label">Platform Uptime<br/><span>enterprise SLA</span></div>
          </div>
        </div>
      </section>

      {/* ── Features ────────────────────────────────────────── */}
      <section className="hp-features" id="features">
        <div className="hp-section-inner">
          <div className="hp-section-label">PLATFORM CAPABILITIES</div>
          <h2 className="hp-section-title">Six Intelligence Engines.<br/>One Unified Platform.</h2>
          <p className="hp-section-desc">Every module is purpose-built for Indian credit underwriting — from MSME loans to corporate exposure analysis.</p>

          <div className="hp-features-grid">
            <div className="hp-feature-card">
              <div className="hp-feature-icon" style={{ background: 'linear-gradient(135deg, #3B82F6, #1D4ED8)' }}>
                <Search size={22} />
              </div>
              <h3>Intelligent Document OCR</h3>
              <p>Extracts structured data from Balance Sheets, P&L Statements, GST Returns, ITR filings, and Bank Statements using multi-layer OCR with table detection.</p>
            </div>

            <div className="hp-feature-card">
              <div className="hp-feature-icon" style={{ background: 'linear-gradient(135deg, #EF4444, #B91C1C)' }}>
                <AlertTriangle size={22} />
              </div>
              <h3>Real-Time Fraud Detection</h3>
              <p>Detects circular trading, shell company patterns, GST-ITR mismatches, director network anomalies, and MCA filing irregularities across 12+ signal vectors.</p>
            </div>

            <div className="hp-feature-card">
              <div className="hp-feature-icon" style={{ background: 'linear-gradient(135deg, #10B981, #047857)' }}>
                <BarChart3 size={22} />
              </div>
              <h3>XGBoost Risk Scoring</h3>
              <p>Probability of Default engine trained on Indian MSME data. SHAP-powered explainability ensures every score is auditable and RBI-compliant.</p>
            </div>

            <div className="hp-feature-card">
              <div className="hp-feature-icon" style={{ background: 'linear-gradient(135deg, #8B5CF6, #6D28D9)' }}>
                <FileText size={22} />
              </div>
              <h3>Auto CAM Generation</h3>
              <p>Generates comprehensive Credit Appraisal Memos with financial analysis, risk commentary, and lending recommendations — ready for committee review.</p>
            </div>

            <div className="hp-feature-card">
              <div className="hp-feature-icon" style={{ background: 'linear-gradient(135deg, #F59E0B, #D97706)' }}>
                <TrendingUp size={22} />
              </div>
              <h3>Early Warning System</h3>
              <p>Continuous portfolio monitoring with automated alerts on deteriorating financials, negative news sentiment via FinBERT, and regulatory red flags.</p>
            </div>

            <div className="hp-feature-card">
              <div className="hp-feature-icon" style={{ background: 'linear-gradient(135deg, #06B6D4, #0E7490)' }}>
                <Brain size={22} />
              </div>
              <h3>RAG Knowledge Engine</h3>
              <p>Retrieval-Augmented Generation powered by LangChain enables contextual Q&A on uploaded documents and cross-references RBI circulars for compliance checks.</p>
            </div>
          </div>
        </div>
      </section>

      {/* ── How It Works ────────────────────────────────────── */}
      <section className="hp-how" id="how-it-works">
        <div className="hp-section-inner">
          <div className="hp-section-label">WORKFLOW</div>
          <h2 className="hp-section-title">From Document Upload<br/>to Decision — In Minutes.</h2>

          <div className="hp-steps">
            <div className="hp-step">
              <div className="hp-step-num">01</div>
              <div className="hp-step-content">
                <h4>Upload Financial Documents</h4>
                <p>Drag-and-drop Balance Sheet PDFs, GST Returns, ITR filings, and bank statements. Our OCR engine handles scanned and digital documents alike.</p>
              </div>
            </div>
            <div className="hp-step-arrow"><ChevronRight size={20} /></div>

            <div className="hp-step">
              <div className="hp-step-num">02</div>
              <div className="hp-step-content">
                <h4>AI Analysis Pipeline</h4>
                <p>KARTA runs fraud detection, financial ratio computation, industry benchmarking, and risk scoring simultaneously across all uploaded data.</p>
              </div>
            </div>
            <div className="hp-step-arrow"><ChevronRight size={20} /></div>

            <div className="hp-step">
              <div className="hp-step-num">03</div>
              <div className="hp-step-content">
                <h4>Review & Decision</h4>
                <p>Receive a complete Credit Appraisal Memo with Approve/Reject recommendation, fraud alerts, SHAP explanations, and PDF export — ready for your credit committee.</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ── Technology ──────────────────────────────────────── */}
      <section className="hp-tech" id="technology">
        <div className="hp-section-inner">
          <div className="hp-section-label">TECHNOLOGY STACK</div>
          <h2 className="hp-section-title">Built on Peer-Reviewed Research.<br/>Engineered for Production.</h2>
          <p className="hp-section-desc">Every component backed by 7 academic research papers specifically validated for Indian financial markets.</p>

          <div className="hp-tech-grid" style={{ gap: '1.25rem' }}>
            <div className="hp-tech-item"><div className="hp-tech-icon" style={{ color: '#0F172A' }}><FileSpreadsheet size={22} /></div><strong>PdfTable</strong><span>Document OCR & Table Extraction</span></div>
            <div className="hp-tech-item"><div className="hp-tech-icon" style={{ color: '#2563EB' }}><Rocket size={22} /></div><strong>XGBoost</strong><span>Gradient-Boosted Risk Scoring</span></div>
            <div className="hp-tech-item"><div className="hp-tech-icon" style={{ color: '#7C3AED' }}><Eye size={22} /></div><strong>SHAP</strong><span>Explainable AI Interpretability</span></div>
            <div className="hp-tech-item"><div className="hp-tech-icon" style={{ color: '#0F172A' }}><BrainCircuit size={22} /></div><strong>LangChain</strong><span>RAG Knowledge Retrieval</span></div>
            <div className="hp-tech-item"><div className="hp-tech-icon" style={{ color: '#059669' }}><PieChart size={22} /></div><strong>FinBERT</strong><span>Financial Sentiment Analysis</span></div>
            <div className="hp-tech-item"><div className="hp-tech-icon" style={{ color: '#DC2626' }}><Server size={22} /></div><strong>FastAPI</strong><span>High-Performance API Layer</span></div>
          </div>
        </div>
      </section>

      {/* ── Compliance ──────────────────────────────────────── */}
      <section className="hp-compliance" id="compliance">
        <div className="hp-section-inner">
          <div className="hp-compliance-grid">
            <div className="hp-compliance-text">
              <div className="hp-section-label">REGULATORY COMPLIANCE</div>
              <h2 className="hp-section-title" style={{ textAlign: 'left' }}>Designed for RBI<br/>Guidelines from Day One.</h2>
              <p className="hp-compliance-desc">KARTA isn't just another AI tool — it's built specifically around Reserve Bank of India regulations for NBFC lending, ensuring every decision you make is auditable and compliant.</p>

              <div className="hp-compliance-checks">
                <div className="hp-check"><CheckCircle size={18} color="#16A34A" /> RBI Master Direction — NBFC Scale Based Regulation</div>
                <div className="hp-check"><CheckCircle size={18} color="#16A34A" /> Fair Practices Code for NBFC Lending</div>
                <div className="hp-check"><CheckCircle size={18} color="#16A34A" /> KYC/AML Compliance Integration Ready</div>
                <div className="hp-check"><CheckCircle size={18} color="#16A34A" /> Immutable Audit Trail for Every Decision</div>
                <div className="hp-check"><CheckCircle size={18} color="#16A34A" /> SHAP-Powered Explainability (No Black-Box Scoring)</div>
                <div className="hp-check"><CheckCircle size={18} color="#16A34A" /> Role-Based Access Control (Admin / Analyst)</div>
              </div>
            </div>

            <div className="hp-compliance-visual">
              <div className="hp-shield-card">
                <Shield size={48} />
                <h3>Enterprise-Grade Security</h3>
                <div className="hp-shield-items">
                  <div>AES-256 Encryption at Rest</div>
                  <div>TLS 1.3 in Transit</div>
                  <div>PostgreSQL with Row-Level Security</div>
                  <div>SHA-256 Password Hashing</div>
                  <div>Admin-Gated User Provisioning</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ── CTA ─────────────────────────────────────────────── */}
      <section className="hp-cta">
        <div className="hp-cta-glow" />
        <div className="hp-section-inner">
          <h2>Ready to Transform Your<br/>Credit Appraisal Process?</h2>
          <p>Join India's leading NBFCs and financial institutions using KARTA's AI-powered credit intelligence platform.</p>
          <div className="hp-cta-actions">
            <Link to="/login" className="hp-btn-white-lg">Login to Platform</Link>
            <Link to="/register" className="hp-btn-outline-white-lg">Request Enterprise Access</Link>
          </div>
        </div>
      </section>

      {/* ── Footer ──────────────────────────────────────────── */}
      <footer className="hp-footer">
        <div className="hp-footer-inner">
          <div className="hp-footer-brand">
            <div className="hp-logo">
              <div className="hp-logo-mark">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="white"><polygon points="12,2 22,20 2,20"/></svg>
              </div>
              <span>KARTA</span>
            </div>
            <p>AI-Powered Credit Intelligence for India's Financial Institutions.</p>
          </div>

          <div className="hp-footer-cols">
            <div className="hp-footer-col">
              <h4>Platform</h4>
              <a href="#features">Document OCR</a>
              <a href="#features">Fraud Detection</a>
              <a href="#features">Risk Scoring</a>
              <a href="#features">CAM Generation</a>
            </div>
            <div className="hp-footer-col">
              <h4>Company</h4>
              <a href="#technology">Research Papers</a>
              <a href="#compliance">Compliance</a>
              <a href="#technology">Technology</a>
              <a href="#">Contact</a>
            </div>
            <div className="hp-footer-col">
              <h4>Legal</h4>
              <a href="#">Privacy Policy</a>
              <a href="#">Terms of Service</a>
              <a href="#">Data Processing</a>
              <a href="#">Cookie Policy</a>
            </div>
          </div>
        </div>

        <div className="hp-footer-bottom">
          <span>&copy; 2026 KARTA AI Technologies Pvt. Ltd. All rights reserved.</span>
          <span>Built with ❤️ in India</span>
        </div>
      </footer>
    </div>
  );
}

export default Home;
