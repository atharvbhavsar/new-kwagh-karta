import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { uploadCompanyDocuments } from '../services/uploadApi';
import { triggerAnalysis } from '../services/analysisApi';
import { FileSpreadsheet, Landmark, Receipt, Paperclip } from 'lucide-react';
import './NewAnalysis.css';

// ── Types ─────────────────────────────────────────────────────────────────────
type FileKey = 'balanceSheet' | 'bankStatement' | 'gstFiling';
interface Files { balanceSheet: File | null; bankStatement: File | null; gstFiling: File | null; }



const MAX_FILE_MB = 10;

// ── Validators ────────────────────────────────────────────────────────────────
const validateCIN    = (v: string) => /^[0-9A-Z]{21}$/.test(v.toUpperCase());
const validatePAN    = (v: string) => /^[A-Z]{5}[0-9]{4}[A-Z]{1}$/.test(v.toUpperCase());
const validateGSTIN  = (v: string) => /^[0-9A-Z]{15}$/.test(v.toUpperCase());
const validateAmount = (v: string) => { const n = Number(v); return n >= 100000 && n <= 100000000; };

// ── Component ─────────────────────────────────────────────────────────────────
function NewAnalysis() {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    companyName: '', cin: '', pan: '', gstin: '', amount: '',
  });
  const [touched, setTouched] = useState<Record<string, boolean>>({});
  const [files, setFiles]     = useState<Files>({ balanceSheet: null, bankStatement: null, gstFiling: null });
  const [confirmed, setConfirmed] = useState(false);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [uploadPct, setUploadPct] = useState(0);
  const [globalError, setGlobalError] = useState('');

  // ── Field-level errors ────────────────────────────────────────────────────
  const errors: Record<string, string> = {};
  if (touched.companyName && form.companyName.length > 0 && form.companyName.length < 5)
    errors.companyName = 'Minimum 5 characters required';
  if (touched.cin && form.cin && !validateCIN(form.cin))
    errors.cin = 'CIN must be exactly 21 alphanumeric characters';
  if (touched.pan && form.pan && !validatePAN(form.pan))
    errors.pan = 'PAN must be exactly 10 valid characters';
  if (touched.gstin && form.gstin && !validateGSTIN(form.gstin))
    errors.gstin = 'GSTIN must be exactly 15 alphanumeric characters';
  if (touched.amount && form.amount && !validateAmount(form.amount))
    errors.amount = 'Invalid loan amount';

  // ── Overall readiness ─────────────────────────────────────────────────────
  const formValid = (
    form.companyName.length >= 5 &&
    validateCIN(form.cin) &&
    validatePAN(form.pan) &&
    validateGSTIN(form.gstin) &&
    validateAmount(form.amount)
  );
  const docsValid  = !!files.balanceSheet && !!files.bankStatement && !!files.gstFiling;
  const canSubmit  = formValid && docsValid && confirmed && !isSubmitting;

  // ── File handler ──────────────────────────────────────────────────────────
  const handleFile = (e: React.ChangeEvent<HTMLInputElement>, key: FileKey) => {
    const f = e.target.files?.[0];
    if (!f) return;
    if (f.size > MAX_FILE_MB * 1024 * 1024) {
      setGlobalError(`${f.name} exceeds ${MAX_FILE_MB}MB limit.`); return;
    }
    if (!f.name.toLowerCase().endsWith('.pdf')) {
      setGlobalError('Only PDF files are accepted.'); return;
    }
    setGlobalError('');
    setFiles(prev => ({ ...prev, [key]: f }));
  };

  const removeFile = (key: FileKey, e: React.MouseEvent) => {
    e.preventDefault(); e.stopPropagation();
    setFiles(prev => ({ ...prev, [key]: null }));
  };

  // ── Submit ────────────────────────────────────────────────────────────────
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!canSubmit) return;
    setGlobalError(''); setIsSubmitting(true); setUploadPct(0);
    try {
      const result = await uploadCompanyDocuments({
        company_name:   form.companyName,
        cin_number:     form.cin,
        gstin_number:   form.gstin,
        pan_number:     form.pan,
        loan_amount:    form.amount,
        balance_sheet:  files.balanceSheet!,
        bank_statement: files.bankStatement!,
        gst_filing:     files.gstFiling!,
        onProgress:     setUploadPct,
      });
      triggerAnalysis(result.analysis_id).catch(console.error);
      navigate(`/analysis?id=${result.analysis_id}`);
    } catch (err: any) {
      setGlobalError(err.userMessage || err.message || 'Upload failed. Check backend connection.');
    } finally { setIsSubmitting(false); }
  };

  const pctDone = [
    form.companyName.length >= 5,
    validateCIN(form.cin),
    validatePAN(form.pan),
    validateGSTIN(form.gstin),
    validateAmount(form.amount),
    !!files.balanceSheet,
    !!files.bankStatement,
    !!files.gstFiling,
  ].filter(Boolean).length;
  const progress = Math.round((pctDone / 8) * 100);

  return (
    <div className="na-page">

      {/* ── Navbar ─────────────────────────────────────────────────────────── */}
      <nav className="na-nav">
        <div className="na-logo">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="#1C335B">
            <polygon points="12,2 22,20 2,20"/>
          </svg>
          KARTA AI
        </div>
        <div className="na-breadcrumb">
          <Link to="/" className="na-bc-link">Home</Link>
          <span className="na-bc-sep">/</span>
          <span className="na-bc-active">New Credit Analysis</span>
        </div>
        <div className="na-nav-right">
          <div className="na-progress-pill">
            <div className="na-progress-bar" style={{ width: `${progress}%` }} />
            <span className="na-progress-label">{progress}% complete</span>
          </div>
        </div>
      </nav>

      {/* ── Page header ─────────────────────────────────────────────────────── */}
      <div className="na-header">
        <div>
          <h1 className="na-title">New Credit Analysis</h1>
          <p className="na-subtitle">Complete all fields and upload required documents to initiate underwriting</p>
        </div>
        <div className="na-status-chip">
          {canSubmit
            ? <><span className="na-dot green" />Ready to submit</>
            : <><span className="na-dot grey" />Awaiting required input</>}
        </div>
      </div>

      {/* ── Global error ─────────────────────────────────────────────────────── */}
      {globalError && (
        <div className="na-global-error">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
          {globalError}
          <button onClick={() => setGlobalError('')} className="na-error-close">✕</button>
        </div>
      )}

      {/* ── Main layout ──────────────────────────────────────────────────────── */}
      <div className="na-body">

        {/* LEFT — Form */}
        <div className="na-panel na-form-panel">
          <div className="na-panel-header">
            <span className="na-panel-badge">01</span>
            <div>
              <div className="na-panel-title">Applicant Information</div>
              <div className="na-panel-sub">All fields are mandatory</div>
            </div>
          </div>

          <form onSubmit={handleSubmit} noValidate>
            {/* Company Name */}
            <div className={`na-field ${errors.companyName ? 'na-field-error' : form.companyName.length >= 5 ? 'na-field-ok' : ''}`}>
              <label className="na-label">Legal Company Name <span className="na-req">*</span></label>
              <input
                className="na-input"
                type="text"
                placeholder="e.g. Bharat Precision Components Pvt. Ltd."
                value={form.companyName}
                onChange={e => setForm(p => ({ ...p, companyName: e.target.value }))}
                onBlur={() => setTouched(p => ({ ...p, companyName: true }))}
              />
              {errors.companyName
                ? <div className="na-hint error">{errors.companyName}</div>
                : <div className="na-hint">Minimum 5 characters · As per MCA registration</div>}
            </div>

            {/* CIN */}
            <div className={`na-field ${errors.cin ? 'na-field-error' : (validateCIN(form.cin) ? 'na-field-ok' : '')}`}>
              <label className="na-label">CIN Number <span className="na-req">*</span></label>
              <div className="na-input-wrap">
                <input
                  className="na-input na-monospace"
                  type="text"
                  placeholder="e.g. U29299GJ2011PTC064872"
                  maxLength={21}
                  value={form.cin}
                  onChange={e => setForm(p => ({ ...p, cin: e.target.value.toUpperCase() }))}
                  onBlur={() => setTouched(p => ({ ...p, cin: true }))}
                />
                <span className="na-char-count">{form.cin.length}/21</span>
              </div>
              {errors.cin
                ? <div className="na-hint error">{errors.cin}</div>
                : <div className="na-hint">Exactly 21 alphanumeric characters · Auto-uppercased</div>}
            </div>

            {/* PAN */}
            <div className={`na-field ${errors.pan ? 'na-field-error' : (validatePAN(form.pan) ? 'na-field-ok' : '')}`}>
              <label className="na-label">PAN Number <span className="na-req">*</span></label>
              <div className="na-input-wrap">
                <input
                  className="na-input na-monospace"
                  type="text"
                  placeholder="e.g. AABCB1234M"
                  maxLength={10}
                  value={form.pan}
                  onChange={e => setForm(p => ({ ...p, pan: e.target.value.toUpperCase() }))}
                  onBlur={() => setTouched(p => ({ ...p, pan: true }))}
                />
                <span className="na-char-count">{form.pan.length}/10</span>
              </div>
              {errors.pan
                ? <div className="na-hint error">{errors.pan}</div>
                : <div className="na-hint">Exactly 10 characters (e.g. ABCDE1234F)</div>}
            </div>

            {/* GSTIN */}
            <div className={`na-field ${errors.gstin ? 'na-field-error' : (validateGSTIN(form.gstin) ? 'na-field-ok' : '')}`}>
              <label className="na-label">GSTIN Number <span className="na-req">*</span></label>
              <div className="na-input-wrap">
                <input
                  className="na-input na-monospace"
                  type="text"
                  placeholder="e.g. 24AABCB1234M1ZX"
                  maxLength={15}
                  value={form.gstin}
                  onChange={e => setForm(p => ({ ...p, gstin: e.target.value.toUpperCase() }))}
                  onBlur={() => setTouched(p => ({ ...p, gstin: true }))}
                />
                <span className="na-char-count">{form.gstin.length}/15</span>
              </div>
              {errors.gstin
                ? <div className="na-hint error">{errors.gstin}</div>
                : <div className="na-hint">Exactly 15 alphanumeric characters · Auto-uppercased</div>}
            </div>

            {/* Loan Amount */}
            <div className={`na-field ${errors.amount ? 'na-field-error' : (validateAmount(form.amount) ? 'na-field-ok' : '')}`}>
              <label className="na-label">Loan Amount Requested <span className="na-req">*</span></label>
              <div className="na-input-prefix-wrap">
                <span className="na-prefix">₹</span>
                <input
                  className="na-input na-prefix-input"
                  type="number"
                  placeholder="e.g. 3500000"
                  min={100000} max={100000000}
                  value={form.amount}
                  onChange={e => setForm(p => ({ ...p, amount: e.target.value }))}
                  onBlur={() => setTouched(p => ({ ...p, amount: true }))}
                />
                {form.amount && validateAmount(form.amount) && (
                  <span className="na-amount-badge">
                    ₹{(Number(form.amount)/100000).toFixed(1)} L
                  </span>
                )}
              </div>
              {errors.amount && <div className="na-hint error">{errors.amount}</div>}
            </div>



            {/* ── Documents ────────────────────────────────────────────────── */}
            <div className="na-section-divider">
              <span className="na-panel-badge">02</span>
              <div>
                <div className="na-panel-title">Document Upload</div>
                <div className="na-panel-sub">PDF only · Max 10MB each · All 3 required</div>
              </div>
            </div>

            {([
              { key: 'balanceSheet' as FileKey,  label: 'Balance Sheet',   sub: '3 years financial statements',  icon: <FileSpreadsheet size={24} strokeWidth={1.5} color="#1C335B" /> },
              { key: 'bankStatement' as FileKey, label: 'Bank Statement',  sub: 'Last 12 months',                icon: <Landmark size={24} strokeWidth={1.5} color="#1C335B" /> },
              { key: 'gstFiling' as FileKey,     label: 'GST Filing',      sub: 'GSTR-1 / GSTR-3B (12 months)', icon: <Receipt size={24} strokeWidth={1.5} color="#1C335B" /> },
            ]).map(({ key, label, sub, icon }) => {
              const file = files[key];
              return (
                <label key={key} className={`na-upload-row ${file ? 'na-upload-done' : ''}`}>
                  <input type="file" accept=".pdf" style={{ display: 'none' }} onChange={e => handleFile(e, key)} />
                  <div className="na-upload-icon">{icon}</div>
                  <div className="na-upload-info">
                    <div className="na-upload-label">{label} <span className="na-req">*</span></div>
                    {file
                      ? <div className="na-upload-filename" style={{ display: 'flex', alignItems: 'center', gap: '4px' }}><Paperclip size={12} /> <span style={{ textOverflow: 'ellipsis', overflow: 'hidden', whiteSpace: 'nowrap'}}>{file.name}</span> <span className="na-file-size" style={{ flexShrink: 0 }}>({(file.size/1048576).toFixed(1)} MB)</span></div>
                      : <div className="na-upload-sub">{sub}</div>}
                  </div>
                  <div className="na-upload-action">
                    {file
                      ? (<>
                          <span className="na-upload-check">✓ Uploaded</span>
                          <button className="na-remove-btn" onClick={e => removeFile(key, e)}>✕</button>
                        </>)
                      : <span className="na-upload-cta">Click to upload PDF</span>}
                  </div>
                </label>
              );
            })}

            {/* Docs progress */}
            <div className="na-docs-progress">
              {[!!files.balanceSheet, !!files.bankStatement, !!files.gstFiling].map((ok, i) => (
                <div key={i} className={`na-doc-pip ${ok ? 'filled' : ''}`} />
              ))}
              <span className="na-docs-count">{[files.balanceSheet, files.bankStatement, files.gstFiling].filter(Boolean).length}/3 documents uploaded</span>
            </div>

            {/* ── Confirmation checkbox ─────────────────────────────────────── */}
            {formValid && docsValid && (
              <label className="na-confirm-row">
                <input
                  type="checkbox"
                  className="na-checkbox"
                  checked={confirmed}
                  onChange={e => setConfirmed(e.target.checked)}
                />
                <span className="na-confirm-text">
                  I confirm that the entered company details (name, GSTIN) match the uploaded financial documents and are accurate to the best of my knowledge.
                </span>
              </label>
            )}

            {/* ── Readiness summary ─────────────────────────────────────────── */}
            <div className="na-readiness">
              {[
                { label: 'Form fields',   ok: formValid },
                { label: 'Documents',     ok: docsValid },
                { label: 'Data confirmed', ok: confirmed },
              ].map(({ label, ok }) => (
                <div key={label} className={`na-ready-item ${ok ? 'ok' : ''}`}>
                  <span className="na-ready-dot">{ok ? '✓' : '○'}</span>
                  {label}
                </div>
              ))}
            </div>

            {/* ── Submit button ─────────────────────────────────────────────── */}
            <button
              type="submit"
              disabled={!canSubmit}
              className={`na-submit ${canSubmit ? 'na-submit-active' : 'na-submit-disabled'}`}
            >
              {isSubmitting && (
                <div className="na-submit-progress" style={{ width: `${uploadPct}%` }} />
              )}
              <span className="na-submit-inner">
                {isSubmitting
                  ? uploadPct < 100 ? `⬆ Uploading... ${uploadPct}%` : '⚙ Initialising KARTA Analysis...'
                  : canSubmit ? '🚀 Run KARTA Analysis' : 'Complete all requirements to proceed'}
              </span>
            </button>

            <div className="na-footer-note">
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#94a3b8" strokeWidth="2"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
              Documents processed securely · RBI-compliant audit trail maintained
            </div>

          </form>
        </div>

        {/* RIGHT — Info sidebar */}
        <div className="na-panel na-info-panel">

          <div className="na-panel-header">
            <span className="na-panel-badge">AI</span>
            <div>
              <div className="na-panel-title">KARTA Analysis Pipeline</div>
              <div className="na-panel-sub">7-step automated underwriting</div>
            </div>
          </div>

          <div className="na-pipeline">
            {[
              { n: '1', label: 'Document OCR',        sub: 'PP-Structure + Textract extraction' },
              { n: '2', label: 'Financial Parsing',    sub: 'Balance sheet & P&L normalization' },
              { n: '3', label: 'Fraud Detection',      sub: 'GST mismatch + Circular trading' },
              { n: '4', label: 'News Intelligence',    sub: 'FinBERT NLP + Google News RSS' },
              { n: '5', label: 'Credit Scoring',       sub: 'XGBoost + SHAP explainability' },
              { n: '6', label: 'CAM Generation',       sub: 'Cohere AI + Python-docx' },
              { n: '7', label: 'Decision Output',      sub: 'APPROVE / REJECT with rationale' },
            ].map(({ n, label, sub }) => (
              <div key={n} className="na-pipe-step">
                <div className="na-pipe-num">{n}</div>
                <div className="na-pipe-content">
                  <div className="na-pipe-label">{label}</div>
                  <div className="na-pipe-sub">{sub}</div>
                </div>
              </div>
            ))}
          </div>

          <div className="na-info-divider" />

          <div className="na-requirements">
            <div className="na-req-title">Document Requirements</div>
            {[
              { doc: 'Balance Sheet', req: 'Last 3 financial years · CA certified', icon: <FileSpreadsheet size={16} strokeWidth={2} color="#1C335B" /> },
              { doc: 'Bank Statement', req: 'Last 12 months · All operating accounts', icon: <Landmark size={16} strokeWidth={2} color="#1C335B" /> },
              { doc: 'GST Filing', req: 'GSTR-1 + GSTR-3B · Last 12 months', icon: <Receipt size={16} strokeWidth={2} color="#1C335B" /> },
            ].map(({ doc, req, icon }) => (
              <div key={doc} className="na-req-row">
                <div className="na-req-doc" style={{ display: 'flex', alignItems: 'center', gap: '6px' }}>{icon} {doc}</div>
                <div className="na-req-detail">{req}</div>
              </div>
            ))}
          </div>

          <div className="na-info-divider" />

          <div className="na-sla">
            <div className="na-sla-item">
              <div className="na-sla-val">~4 min</div>
              <div className="na-sla-key">Avg. analysis time</div>
            </div>
            <div className="na-sla-item">
              <div className="na-sla-val">94.2%</div>
              <div className="na-sla-key">Model accuracy</div>
            </div>
            <div className="na-sla-item">
              <div className="na-sla-val">RBI</div>
              <div className="na-sla-key">Compliant</div>
            </div>
          </div>

        </div>
      </div>
    </div>
  );
}

export default NewAnalysis;
