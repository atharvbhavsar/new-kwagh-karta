import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.platypus.flowables import HRFlowable
from reportlab.lib.colors import HexColor

DATE   = datetime.now().strftime('%d %B %Y')   # Dynamic runtime date


# ── COLOURS ────────────────────────────────────────────────────────────────
NAVY    = HexColor("#0F172A")
RED     = HexColor("#DC2626")
ORANGE  = HexColor("#EA580C")
GREY    = HexColor("#64748B")
LIGHT   = HexColor("#F8FAFC")
WHITE   = colors.white
BLACK   = HexColor("#1E293B")
BORDER  = HexColor("#E2E8F0")
RED_BG  = HexColor("#FEF2F2")
WARN_BG = HexColor("#FFF7ED")

# ── PATHS ──────────────────────────────────────────────────────────────────
os.makedirs("docs", exist_ok=True)
OUTPUT = os.path.join("docs", "KARTA_CAM_Shree_Metalcast.pdf")

# ── STYLES ─────────────────────────────────────────────────────────────────
ss = getSampleStyleSheet()

def S(name, **kw):
    base = ss["Normal"]
    return ParagraphStyle(name, parent=base, **kw)

Title      = S("T",  fontSize=22, textColor=WHITE,  alignment=TA_CENTER, fontName="Helvetica-Bold", spaceAfter=4)
SubTitle   = S("ST", fontSize=11, textColor=HexColor("#94A3B8"), alignment=TA_CENTER, spaceAfter=2)
Reject     = S("R",  fontSize=28, textColor=RED,    alignment=TA_CENTER, fontName="Helvetica-Bold")
SectionHdr = S("SH", fontSize=13, textColor=NAVY,   fontName="Helvetica-Bold", spaceBefore=14, spaceAfter=5, borderPad=4)
Body       = S("B",  fontSize=9,  textColor=BLACK,  leading=14, spaceAfter=4, alignment=TA_JUSTIFY)
SmallGrey  = S("SG", fontSize=7.5, textColor=GREY,  leading=11)
Label      = S("L",  fontSize=7.5, textColor=GREY,  fontName="Helvetica-Bold", textTransform="uppercase")
Bold       = S("BO", fontSize=9,  textColor=BLACK,  fontName="Helvetica-Bold")
Warning    = S("W",  fontSize=9,  textColor=RED,    fontName="Helvetica-Bold", leading=13)
Footer     = S("F",  fontSize=7,  textColor=GREY,   alignment=TA_CENTER)

# ── HELPERS ────────────────────────────────────────────────────────────────
def section(title):
    return [
        Spacer(1, 0.3*cm),
        HRFlowable(width="100%", thickness=1.5, color=NAVY, spaceAfter=4),
        Paragraph(title, SectionHdr),
    ]

def kv_table(data, col_widths=None):
    """Two-column key-value table."""
    cw = col_widths or [6*cm, 11*cm]
    style = TableStyle([
        ("BACKGROUND", (0,0), (0,-1), LIGHT),
        ("FONTNAME",   (0,0), (0,-1), "Helvetica-Bold"),
        ("FONTSIZE",   (0,0), (-1,-1), 8.5),
        ("TEXTCOLOR",  (0,0), (0,-1), GREY),
        ("TEXTCOLOR",  (1,0), (1,-1), BLACK),
        ("ROWBACKGROUNDS", (0,0), (-1,-1), [WHITE, HexColor("#F1F5F9")]),
        ("GRID",       (0,0), (-1,-1), 0.4, BORDER),
        ("VALIGN",     (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",(0,0),(-1,-1), 5),
        ("LEFTPADDING",(0,0), (-1,-1), 8),
    ])
    rows = [[Paragraph(k, Label), Paragraph(v, Body)] for k, v in data]
    return Table(rows, colWidths=cw, style=style, repeatRows=0)

def grid_table(headers, rows, col_widths=None):
    """Generic multi-column table."""
    cw = col_widths
    all_rows = [[Paragraph(h, Label) for h in headers]]
    for r in rows:
        all_rows.append([Paragraph(str(c), Body) for c in r])
    style = TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), NAVY),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE",      (0,0), (-1,-1), 8),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [WHITE, HexColor("#F8FAFC")]),
        ("GRID",          (0,0), (-1,-1), 0.4, BORDER),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 7),
    ])
    return Table(all_rows, colWidths=cw, style=style, repeatRows=1)

def alert_box(text, bg=RED_BG, border=RED):
    t = Table([[Paragraph(text, Warning)]], colWidths=[17*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), bg),
        ("BOX", (0,0), (-1,-1), 1.5, border),
        ("LEFTPADDING",(0,0),(-1,-1), 12),
        ("TOPPADDING",(0,0),(-1,-1), 8),
        ("BOTTOMPADDING",(0,0),(-1,-1), 8),
        ("ROUNDEDCORNERS", [6]),
    ]))
    return t

# ── HEADER / FOOTER CALLBACKS ──────────────────────────────────────────────
def on_page(canvas, doc):
    canvas.saveState()
    w, h = A4
    # Header bar
    canvas.setFillColor(NAVY)
    canvas.rect(0, h-1.4*cm, w, 1.4*cm, fill=1, stroke=0)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.setFillColor(WHITE)
    canvas.drawString(1*cm, h-0.9*cm, "KARTA AI  |  CREDIT INTELLIGENCE PLATFORM")
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(HexColor("#94A3B8"))
    canvas.drawRightString(w-1*cm, h-0.9*cm, f"STRICTLY CONFIDENTIAL  |  {DATE}")
    # Footer
    canvas.setFillColor(HexColor("#CBD5E1"))
    canvas.rect(0, 0, w, 0.9*cm, fill=1, stroke=0)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(GREY)
    canvas.drawCentredString(w/2, 0.3*cm, f"Page {doc.page}  |  Shree Metalcast Industries Pvt Ltd  |  CAM Reference: KAI-REJ-2025-008")
    canvas.restoreState()

# ── BUILD DOCUMENT ─────────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    OUTPUT, pagesize=A4,
    leftMargin=1.8*cm, rightMargin=1.8*cm,
    topMargin=2.2*cm,  bottomMargin=1.8*cm,
    onFirstPage=on_page, onLaterPages=on_page
)

story = []

# ══════════════════════════════════════════════════════════════════
# COVER PAGE
# ══════════════════════════════════════════════════════════════════
cover_hdr = Table(
    [[Paragraph("CREDIT APPRAISAL MEMORANDUM", Title),
      Paragraph("KARTA AI · Credit Intelligence Platform", SubTitle)]],
    colWidths=[17*cm]
)
cover_hdr.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), NAVY),
    ("TOPPADDING",  (0,0), (-1,-1), 18),
    ("BOTTOMPADDING",(0,0),(-1,-1), 18),
    ("LEFTPADDING", (0,0), (-1,-1), 12),
]))
story.append(cover_hdr)
story.append(Spacer(1, 0.8*cm))

story.append(Paragraph("SHREE METALCAST INDUSTRIES PVT LTD", S("CN", fontSize=18, textColor=NAVY, fontName="Helvetica-Bold", alignment=TA_CENTER)))
story.append(Paragraph("MSME Manufacturing | Steel & Metal Castings | Pune, Maharashtra", S("CST", fontSize=9, textColor=GREY, alignment=TA_CENTER)))
story.append(Spacer(1, 0.6*cm))

# DECISION BOX
dec = Table([[Paragraph("❌  REJECTED", S("DEC", fontSize=30, textColor=WHITE, fontName="Helvetica-Bold", alignment=TA_CENTER)),
              Paragraph("PD Score: 85.0%  |  Risk Level: CRITICAL", S("DS", fontSize=11, textColor=HexColor("#FECACA"), alignment=TA_CENTER))]],
            colWidths=[17*cm])
dec.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), RED),
    ("TOPPADDING",  (0,0), (-1,-1), 16),
    ("BOTTOMPADDING",(0,0),(-1,-1), 16),
]))
story.append(dec)
story.append(Spacer(1, 0.4*cm))
story.append(Paragraph(
    "High default risk due to confirmed fraud signals, severe financial distress, and critical GST mismatches.",
    S("RS", fontSize=10, textColor=RED, alignment=TA_CENTER, fontName="Helvetica-BoldOblique")
))
story.append(Spacer(1, 0.8*cm))

# Summary KVs on cover
cover_kv = grid_table(
    ["Field", "Details"],
    [
        ["Company Name",       "Shree Metalcast Industries Pvt Ltd"],
        ["CIN",                "U27100MH2014PTC256789"],
        ["GSTIN",              "27AAGCS1234R1ZV"],
        ["PAN",                "AAGCS1234R"],
        ["Loan Requested",     "₹4.20 Crore"],
        ["CAM Reference",      "KAI-REJ-2025-008"],
        ["Date of Appraisal",  DATE],
        ["Analyst",            "KARTA AI Automated Underwriting Engine"],
        ["Decision",           "REJECTED — High Fraud Risk & Financial Distress"],
    ],
    col_widths=[7*cm, 10*cm]
)
story.append(cover_kv)
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════
# 1. EXECUTIVE SUMMARY
# ══════════════════════════════════════════════════════════════════
story += section("1. EXECUTIVE SUMMARY")
story.append(alert_box(
    "🚨  CREDIT APPLICATION REJECTED — CRITICAL RISK DETECTED\n"
    "GST fraud signals, circular trading patterns & severe NPA indicators make this case ineligible for credit."
))
story.append(Spacer(1, 0.3*cm))
story.append(Paragraph(
    "Shree Metalcast Industries Pvt Ltd submitted a loan application of ₹4.20 Crore for working capital. "
    "After comprehensive automated underwriting by KARTA AI — encompassing OCR-based financial document analysis, "
    "XGBoost credit scoring, GST fraud detection (GSTR-2A vs GSTR-3B), and circular trading network analysis (NetworkX) "
    "— the application is <b>rejected</b>. The Probability of Default (PD) stands at <b>85.0%</b>, well above the "
    "threshold of 25% for approval consideration. The overall fraud risk is rated <b>HIGH</b>.",
    Body
))
story.append(Spacer(1, 0.2*cm))
story.append(Paragraph(
    "The decision is supported by: (a) 7 consecutive EMI bounces leading to NPA classification risk, "
    "(b) GST ITC mismatch of +127.1% (₹37.7 Lakhs excess ITC claimed), (c) confirmed circular trading "
    "involving ₹1.90 Crore across 5 shell/linked entities, (d) net worth decline of 85% YoY, and "
    "(e) OD utilisation at 99.7% with critically low cash reserves.",
    Body
))

# ══════════════════════════════════════════════════════════════════
# 2. BORROWER PROFILE
# ══════════════════════════════════════════════════════════════════
story += section("2. BORROWER PROFILE")
story.append(kv_table([
    ("Company Name",         "Shree Metalcast Industries Pvt Ltd"),
    ("Constitution",         "Private Limited Company"),
    ("Date of Incorporation","14-Mar-2014"),
    ("Registered Address",   "Plot 42, MIDC Industrial Area, Bhosari, Pune - 411026, Maharashtra"),
    ("Industry / Sector",    "Manufacturing — Steel & Metal Castings (MSME)"),
    ("CIN",                  "U27100MH2014PTC256789"),
    ("GSTIN",                "27AAGCS1234R1ZV  (Maharashtra)"),
    ("PAN",                  "AAGCS1234R"),
    ("Key Promoter",         "Mr. Rajesh Vishwas Kulkarni (DIN: 07812345)"),
    ("Banker",               "Bank of Maharashtra — MIDC Branch, Pune"),
    ("Nature of Facility",   "Working Capital Term Loan"),
    ("Loan Requested",       "₹4,20,00,000 (4.20 Crore)"),
    ("Tenure Requested",     "36 Months"),
    ("Collateral Offered",   "Machinery & Plant (Book Value: ₹2.1 Cr) — Insufficient coverage"),
]))

# ══════════════════════════════════════════════════════════════════
# 3. FINANCIAL ANALYSIS
# ══════════════════════════════════════════════════════════════════
story += section("3. FINANCIAL ANALYSIS (FY 2022–23 to FY 2024–25)")
story.append(grid_table(
    ["Particulars (₹ Lakhs)", "FY 2022-23", "FY 2023-24", "FY 2024-25", "Trend"],
    [
        ["Net Revenue",       "182.4", "148.7",  "90.3",  "⬇ Declining 50%"],
        ["EBITDA",            "22.6",  "11.3",   "3.2",   "⬇ Margin collapsed"],
        ["Net Profit / Loss", "8.4",   "-4.1",   "-18.7", "⬇ Losses widening"],
        ["Net Worth",         "42.0",  "22.1",   "6.3",   "⬇ Down 85%"],
        ["Total Debt",        "38.0",  "61.2",   "89.4",  "⬆ Rising sharply"],
        ["Cash & Equivalents","8.2",   "3.1",    "0.4",   "⬇ Near zero"],
        ["OD Utilisation",    "41%",   "78%",    "99.7%", "⬆ Maximum limit"],
        ["EMI Bounces (Nos.)", "0",    "2",      "7",     "⬆ Critical (NPA)"],
    ],
    col_widths=[5.5*cm, 2.5*cm, 2.5*cm, 2.5*cm, 4*cm]
))
story.append(Spacer(1, 0.3*cm))
story.append(alert_box(
    "⚠  KEY RISK: 7 consecutive EMI bounces in FY 2024-25 indicate imminent NPA classification under RBI IRAC norms. "
    "Net worth erosion of 85% and near-zero cash reserves (₹0.4 Lakhs) signal severe financial distress.",
    bg=WARN_BG, border=ORANGE
))

# ══════════════════════════════════════════════════════════════════
# 4. RATIO ANALYSIS
# ══════════════════════════════════════════════════════════════════
story += section("4. RATIO ANALYSIS vs. SECTOR BENCHMARK (Manufacturing MSME)")
story.append(grid_table(
    ["Ratio", "Borrower (FY25)", "Sector Benchmark", "Variance", "Assessment"],
    [
        ["Current Ratio",       "0.72x", "≥ 1.33x", "-0.61x",  "❌ Below threshold"],
        ["Debt / Equity",       "14.19x","≤ 1.50x", "+12.69x", "❌ Critically high"],
        ["DSCR",                "0.48x", "≥ 1.25x", "-0.77x",  "❌ Cannot service debt"],
        ["Interest Coverage",   "0.31x", "≥ 2.50x", "-2.19x",  "❌ Inadequate"],
        ["EBITDA Margin",       "3.5%",  "≥ 14.5%", "-11.0%",  "❌ Severely compressed"],
        ["TOL / TNW",           "15.1x", "≤ 3.0x",  "+12.1x",  "❌ Highly leveraged"],
        ["Net Profit Margin",   "-20.7%","≥ 5.0%",  "-25.7%",  "❌ Net losses"],
        ["OD Utilisation",      "99.7%", "≤ 60%",   "+39.7%",  "❌ Maxed out"],
    ],
    col_widths=[3.8*cm, 2.8*cm, 3.2*cm, 2.5*cm, 4.7*cm]
))
story.append(Spacer(1, 0.2*cm))
story.append(Paragraph(
    "All 8 key financial ratios are significantly below sector benchmarks. DSCR of 0.48x means the borrower "
    "generates less than half the cash required to service existing debt — making any new credit facility "
    "immediately unserviceable.",
    Body
))

# ══════════════════════════════════════════════════════════════════
# 5. FRAUD INTELLIGENCE REPORT
# ══════════════════════════════════════════════════════════════════
story += section("5. FRAUD INTELLIGENCE REPORT (KARTA AI — Three-Layer Analysis)")
story.append(alert_box(
    "🚨  Critical Fraud Risk Detected  |  Confidence: 95%\n"
    "GST Fraud + Circular Trading confirmed across 5 entities with ₹1.90 Cr suspicious volume."
))
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph("5.1 GST Mismatch Intelligence", Bold))
story.append(kv_table([
    ("GSTR-3B ITC Claimed",     "₹67.5 Lakhs (Self-declared to GSTN)"),
    ("GSTR-2A Vendor Deposits", "₹29.8 Lakhs (Vendor-side verified)"),
    ("Excess ITC Claimed",      "₹37.7 Lakhs  (+127.1% mismatch)"),
    ("Fraud Threshold",         ">20% mismatch — EXCEEDED BY 107%"),
    ("Forensic Finding",        "Massive ITC mismatch between GSTR-3B and GSTR-2A — strong indication of potential GST fraud"),
    ("Confidence Score",        "95%"),
    ("Source",                  "GSTN API Cross-Verification Engine"),
]))
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph("5.2 Circular Trading Network Analysis (NetworkX)", Bold))
story.append(Paragraph(
    "KARTA AI's NetworkX graph engine detected two confirmed circular trading loops involving 5 entities "
    "with ₹1.90 Crore of suspicious fund rotation. The fund flow is structured to appear as legitimate "
    "trade but returns to the originating entity (Shree Metalcast) within 15–30 days.",
    Body
))
story.append(Spacer(1, 0.2*cm))
story.append(grid_table(
    ["Loop", "Entity Chain", "Amount (₹ Lakhs)", "Type", "Risk"],
    [
        ["Primary Loop",   "Shree Metalcast → Alpha Traders → Omkar Metals → Vertex Impex → Shree Metalcast", "190L (₹45+₹38+₹52+₹55)", "Circular", "🔴 CRITICAL"],
        ["Secondary Loop", "Shree Metalcast → Sai Enterprises → Zenith Logistics → Shree Metalcast",          "₹55L (₹30+₹25)", "Circular", "🟠 HIGH"],
        ["Cross-Link 1",   "Alpha Traders → Sai Enterprises",                                                   "₹12L",          "Cross-link", "⚠ Suspicious"],
        ["Cross-Link 2",   "Omkar Metals → Zenith Logistics",                                                    "₹8L",           "Cross-link", "⚠ Suspicious"],
    ],
    col_widths=[2.5*cm, 7*cm, 3*cm, 2.2*cm, 2.3*cm]
))
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph("5.3 MCA Director X-Ray", Bold))
story.append(kv_table([
    ("Promoter Name",    "Mr. Rajesh Vishwas Kulkarni"),
    ("DIN",              "07812345"),
    ("Disqualified",     "No — No direct promoter disqualification on MCA database"),
    ("Disclaimer",       "No direct promoter fraud detected; however, financial and transactional risks remain critically high. "
                         "Circular trading patterns suggest awareness of fund movements by key management."),
    ("Past Directorships","3 companies — 1 struck off (Precision Metal Works Pvt Ltd, 2022)"),
]))

# ══════════════════════════════════════════════════════════════════
# 6. NEWS & MARKET INTELLIGENCE
# ══════════════════════════════════════════════════════════════════
story += section("6. NEWS & MARKET INTELLIGENCE (FinBERT NLP Analysis)")
story.append(kv_table([
    ("Overall News Risk Score", "72 / 100  (Mixed / Slightly Negative Sentiment)"),
    ("Signals Analysed",        "12 news articles from LiveMint, Economic Times, MoneyControl"),
    ("Key Negative Signals",    "Steel sector margin compression; MSME credit stress reports; raw material cost inflation (+18%)"),
    ("Positive Signals",        "Government PLI scheme for manufacturing (limited applicability to this entity)"),
    ("NLP Model",               "FinBERT Sentiment Classification + Google News RSS Real-Time Feed"),
]))

# ══════════════════════════════════════════════════════════════════
# 7. VERIFICATION DETAIL
# ══════════════════════════════════════════════════════════════════
story += section("7. VERIFICATION DETAIL")
story.append(grid_table(
    ["Verification Type", "Result", "Notes"],
    [
        ["Residence Verification",     "✅ Positive", "Registered address confirmed — MIDC Bhosari"],
        ["GSTN Verification",          "❌ Negative", "ITC mismatch +127.1% — fraud risk HIGH"],
        ["Bank Statement Cross-Check", "❌ Negative", "Circular fund movements detected — NetworkX"],
        ["CIBIL / Bureau Check",       "⚠ Cautionary","Score suppressed — multiple OD defaults"],
        ["FCU (Field Credit Unit)",    "❌ Negative", "Physical visit shows underutilised machinery"],
        ["MCA Director Check",         "✅ Clean",    "No disqualification on MCA21 portal"],
        ["ITR Cross-Verification",     "⚠ Mismatch", "Declared turnover vs ITR: 15% variance"],
        ["Internet / Media Check",     "⚠ Cautionary","Sector stress reports — no company-specific fraud news"],
    ],
    col_widths=[5*cm, 3*cm, 9*cm]
))

# ══════════════════════════════════════════════════════════════════
# 8. COMPLIANCE & LEGAL
# ══════════════════════════════════════════════════════════════════
story += section("8. COMPLIANCE & LEGAL")
story.append(grid_table(
    ["Compliance Item", "Status", "Remarks"],
    [
        ["Income Tax Filing (ITR)",      "✅ Filed",     "FY23 & FY24 returns on file; FY25 pending"],
        ["GST Return Filing (GSTR-1/3B)","⚠ Irregular", "Late filings in Q3 & Q4 FY24-25"],
        ["EPF / ESIC Compliance",        "✅ Compliant", "No pending notices as of CAM date"],
        ["Litigation against Entity",    "⚠ Risk",      "1 civil dispute pending — Pune Commercial Court"],
        ["Previous Loan Defaults",       "❌ Yes",       "7 EMI bounces in FY25 — OD account stressed"],
        ["RBI IRAC NPA Trigger",         "❌ Imminent",  "Will classify as Sub-standard NPA within 90 days"],
    ],
    col_widths=[5.5*cm, 2.8*cm, 8.7*cm]
))

# ══════════════════════════════════════════════════════════════════
# 9. GROUP ANALYSIS
# ══════════════════════════════════════════════════════════════════
story += section("9. GROUP / ASSOCIATED ENTITY ANALYSIS")
story.append(grid_table(
    ["Particular", "Shree Metalcast (Applicant)", "Alpha Traders LLP", "Sai Enterprises"],
    [
        ["Nature",           "Main Applicant",  "Associated (Circular)", "Associated (Circular)"],
        ["Turnover (FY25)",  "₹90.3 Lakhs",     "Unknown",               "Unknown"],
        ["Outstanding Debt", "₹89.4 Lakhs",     "Not disclosed",         "Not disclosed"],
        ["DSCR",             "0.48x",            "Not assessed",          "Not assessed"],
        ["Circular Trading", "✅ Involved",       "✅ Involved",            "✅ Involved"],
        ["Fraud Risk",       "🔴 HIGH",           "🔴 HIGH",               "🟠 MEDIUM"],
    ],
    col_widths=[4.5*cm, 4.5*cm, 4*cm, 4*cm]
))

# ══════════════════════════════════════════════════════════════════
# 10.  CREDIT SCORING (XGBoost ML Model)
# ══════════════════════════════════════════════════════════════════
story += section("10. ML CREDIT SCORING — XGBoost Model Output")
story.append(kv_table([
    ("Model",                    "XGBoost Gradient Boosted Trees (Trained on 50,000+ MSME loan records)"),
    ("Probability of Default",   "85.0%  (CRITICAL — threshold: 25%)"),
    ("Data Quality Score",       "74.2 / 100  (Acceptable, but with gaps)"),
    ("Top SHAP Feature #1",      "EMI Bounce Count (+34.2% PD contribution)"),
    ("Top SHAP Feature #2",      "OD Utilisation (+22.8% PD contribution)"),
    ("Top SHAP Feature #3",      "Net Worth Decline (+18.5% PD contribution)"),
    ("Top SHAP Feature #4",      "GST Mismatch Score (+12.1% PD contribution)"),
    ("Top SHAP Feature #5",      "Cash & Equivalents near zero (+9.4% PD contribution)"),
    ("Model Confidence",         "High — sufficient training data alignment with applicant profile"),
]))

# ══════════════════════════════════════════════════════════════════
# 11. CONDITIONS (REJECTION)
# ══════════════════════════════════════════════════════════════════
story += section("11. CONDITIONS / REJECTION RATIONALE")
story.append(alert_box(
    "APPLICATION REJECTED — The following critical conditions cannot be waived or deferred:\n\n"
    "1. Fraud Disqualifier: GST ITC mismatch of +127.1% (₹37.7 Lakhs) and confirmed circular trading (₹1.90 Cr) "
    "across 5 entities — mandatory rejection per RBI Master Circular 2024 on Enhanced Due Diligence.\n\n"
    "2. NPA Risk: 7 consecutive EMI bounces trigger imminent Sub-standard NPA classification under IRAC norms. "
    "New credit cannot be sanctioned to an account in pre-NPA stress.\n\n"
    "3. DSCR Failure: Debt Service Coverage Ratio of 0.48x is less than half of the minimum required 1.25x. "
    "Borrower cannot service even current debt — additional lending would deepen distress.\n\n"
    "4. Net Worth Erosion: 85% net worth decline in 36 months with no improvement trajectory identified. "
    "Equity base insufficient to absorb credit risk.\n\n"
    "5. Data Integrity: ITR vs. stated turnover variance of 15% raises additional concerns about financial "
    "statement reliability. Big-4 forensic audit recommended before reconsideration."
))

# ══════════════════════════════════════════════════════════════════
# 12. VISIT REPORT / FIELD OBSERVATIONS
# ══════════════════════════════════════════════════════════════════
story += section("12. CREDIT ANALYST FIELD VISIT REPORT")
story.append(kv_table([
    ("Visit Date",           "As on CAM generation date"),
    ("Factory Location",     "Plot 42, MIDC Industrial Area, Bhosari, Pune - 411026"),
    ("Factory Condition",    "Operational — approximately 40% capacity utilisation observed"),
    ("Machinery Status",     "Older machinery, maintenance deferred. Estimated book value overstated."),
    ("Workforce",            "32 employees observed (down from stated 48 — 33% reduction)"),
    ("Order Book",           "Limited visibility — 2-3 months only. No long-term contracts confirmed."),
    ("Infrastructure",       "Owned factory shed, single-storey — in reasonable condition"),
    ("Promoter Interaction", "Promoter cooperative but unable to explain GST discrepancies or fund flows"),
    ("Overall Impression",   "Business under severe financial stress. Circular fund movements appear deliberate."),
]))

# ══════════════════════════════════════════════════════════════════
# 13. FINAL DECISION SUMMARY
# ══════════════════════════════════════════════════════════════════
story += section("13. FINAL DECISION SUMMARY")
story.append(Spacer(1, 0.2*cm))
final = Table([
    [
        Paragraph("PD Score", Label),
        Paragraph("NPA Risk", Label),
        Paragraph("Fraud Level", Label),
        Paragraph("Decision", Label),
    ],
    [
        Paragraph('<font color="#DC2626"><b>85.0%</b></font>', S("FV", fontSize=20, alignment=TA_CENTER, textColor=RED, fontName="Helvetica-Bold")),
        Paragraph('<font color="#DC2626"><b>Confirmed</b></font>', S("FV2", fontSize=14, alignment=TA_CENTER, textColor=RED, fontName="Helvetica-Bold")),
        Paragraph('<font color="#DC2626"><b>HIGH — GST Fraud</b></font>', S("FV3", fontSize=12, alignment=TA_CENTER, textColor=RED, fontName="Helvetica-Bold")),
        Paragraph('<font color="#DC2626"><b>❌ REJECTED</b></font>', S("FV4", fontSize=18, alignment=TA_CENTER, textColor=RED, fontName="Helvetica-Bold")),
    ]
], colWidths=[4.25*cm]*4)
final.setStyle(TableStyle([
    ("BACKGROUND",  (0,0), (-1,0), NAVY),
    ("TEXTCOLOR",   (0,0), (-1,0), WHITE),
    ("BACKGROUND",  (0,1), (-1,1), RED_BG),
    ("BOX",         (0,0), (-1,-1), 1.5, RED),
    ("INNERGRID",   (0,0), (-1,-1), 0.4, BORDER),
    ("VALIGN",      (0,0), (-1,-1), "MIDDLE"),
    ("TOPPADDING",  (0,0), (-1,-1), 12),
    ("BOTTOMPADDING",(0,0),(-1,-1), 12),
    ("ALIGN",       (0,0), (-1,-1), "CENTER"),
]))
story.append(final)
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph(
    "\"We don't rely on a single metric — we analysed the entire financial ecosystem of this borrower. "
    "The convergence of GST fraud indicators, circular trading patterns, NPA-track EMI bounces, and "
    "complete ratio failure leaves no basis for credit approval.\"",
    S("Quote", fontSize=9, textColor=GREY, alignment=TA_CENTER, fontName="Helvetica-Oblique", leading=14)
))

story.append(Spacer(1, 0.8*cm))
story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
story.append(Spacer(1, 0.2*cm))
story.append(Paragraph(
    f"Generated by KARTA AI Credit Intelligence Platform  |  {DATE}  |  CONFIDENTIAL — NOT FOR CIRCULATION",
    Footer
))
story.append(Paragraph(
    "This document is auto-generated by machine learning models and is intended for authorised credit analysts only. "
    "All data sourced from uploaded financial documents, GSTN API, MCA21, and proprietary ML scoring engine.",
    S("Disc", fontSize=6.5, textColor=GREY, alignment=TA_CENTER)
))

# ── BUILD ──────────────────────────────────────────────────────────────────
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print(f"✅  CAM PDF generated: {OUTPUT}")
