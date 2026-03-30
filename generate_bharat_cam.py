import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak
from reportlab.platypus.flowables import HRFlowable
from reportlab.lib.colors import HexColor

DATE   = datetime.now().strftime('%d %B %Y')

os.makedirs("docs", exist_ok=True)
OUTPUT = os.path.join("docs", "KARTA_CAM_Bharat_Precision.pdf")

NAVY   = HexColor("#0F172A"); GREEN  = HexColor("#16A34A"); DGREEN = HexColor("#14532D")
GREY   = HexColor("#64748B"); LIGHT  = HexColor("#F8FAFC"); WHITE  = colors.white
BLACK  = HexColor("#1E293B"); BORDER = HexColor("#E2E8F0")
GRN_BG = HexColor("#F0FDF4"); AMBER  = HexColor("#D97706"); AMBER_BG = HexColor("#FFFBEB")

ss = getSampleStyleSheet()
def S(name, **kw): return ParagraphStyle(name, parent=ss["Normal"], **kw)

Title    = S("T",  fontSize=22, textColor=WHITE,  alignment=TA_CENTER, fontName="Helvetica-Bold", spaceAfter=4)
SubTitle = S("ST", fontSize=11, textColor=HexColor("#94A3B8"), alignment=TA_CENTER, spaceAfter=2)
SHdr     = S("SH", fontSize=13, textColor=NAVY,   fontName="Helvetica-Bold", spaceBefore=14, spaceAfter=5)
Body     = S("B",  fontSize=9,  textColor=BLACK,  leading=14, spaceAfter=4, alignment=TA_JUSTIFY)
Label    = S("L",  fontSize=7.5,textColor=GREY,   fontName="Helvetica-Bold")
Bold     = S("BO", fontSize=9,  textColor=BLACK,  fontName="Helvetica-Bold")
OK       = S("OK", fontSize=9,  textColor=GREEN,  fontName="Helvetica-Bold", leading=13)
Footer   = S("F",  fontSize=7,  textColor=GREY,   alignment=TA_CENTER)

def section(t): return [Spacer(1,.3*cm), HRFlowable(width="100%",thickness=1.5,color=NAVY,spaceAfter=4), Paragraph(t,SHdr)]

def kv(data, cw=None):
    cw = cw or [6*cm,11*cm]
    rows = [[Paragraph(k,Label), Paragraph(v,Body)] for k,v in data]
    t = Table(rows, colWidths=cw)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(0,-1),LIGHT),("FONTNAME",(0,0),(0,-1),"Helvetica-Bold"),
        ("FONTSIZE",(0,0),(-1,-1),8.5),("TEXTCOLOR",(0,0),(0,-1),GREY),("TEXTCOLOR",(1,0),(1,-1),BLACK),
        ("ROWBACKGROUNDS",(0,0),(-1,-1),[WHITE,HexColor("#F1F5F9")]),("GRID",(0,0),(-1,-1),.4,BORDER),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),("LEFTPADDING",(0,0),(-1,-1),8)]))
    return t

def gt(headers, rows, cw=None):
    all_rows = [[Paragraph(h,Label) for h in headers]] + [[Paragraph(str(c),Body) for c in r] for r in rows]
    t = Table(all_rows, colWidths=cw)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),WHITE),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[WHITE,HexColor("#F8FAFC")]),("GRID",(0,0),(-1,-1),.4,BORDER),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),("LEFTPADDING",(0,0),(-1,-1),7)]))
    return t

def ok_box(text):
    t = Table([[Paragraph(text, OK)]], colWidths=[17*cm])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),GRN_BG),("BOX",(0,0),(-1,-1),1.5,GREEN),
        ("LEFTPADDING",(0,0),(-1,-1),12),("TOPPADDING",(0,0),(-1,-1),8),("BOTTOMPADDING",(0,0),(-1,-1),8)]))
    return t

def amber_box(text):
    t = Table([[Paragraph(text, S("AW",fontSize=9,textColor=AMBER,fontName="Helvetica-Bold",leading=13))]], colWidths=[17*cm])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),AMBER_BG),("BOX",(0,0),(-1,-1),1.5,AMBER),
        ("LEFTPADDING",(0,0),(-1,-1),12),("TOPPADDING",(0,0),(-1,-1),8),("BOTTOMPADDING",(0,0),(-1,-1),8)]))
    return t

def on_page(canvas, doc):
    canvas.saveState(); w,h = A4
    canvas.setFillColor(NAVY); canvas.rect(0,h-1.4*cm,w,1.4*cm,fill=1,stroke=0)
    canvas.setFont("Helvetica-Bold",8); canvas.setFillColor(WHITE)
    canvas.drawString(1*cm,h-.9*cm,"KARTA AI  |  CREDIT INTELLIGENCE PLATFORM")
    canvas.setFont("Helvetica",7.5); canvas.setFillColor(HexColor("#94A3B8"))
    canvas.drawRightString(w-1*cm,h-.9*cm,f"STRICTLY CONFIDENTIAL  |  {DATE}")
    canvas.setFillColor(HexColor("#CBD5E1")); canvas.rect(0,0,w,.9*cm,fill=1,stroke=0)
    canvas.setFont("Helvetica",7); canvas.setFillColor(GREY)
    canvas.drawCentredString(w/2,.3*cm,f"Page {doc.page}  |  Bharat Precision Components Pvt. Ltd.  |  CAM Reference: KAI-APR-2026-009")
    canvas.restoreState()

doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=1.8*cm, rightMargin=1.8*cm, topMargin=2.2*cm, bottomMargin=1.8*cm)
story = []

# COVER
cover_hdr = Table([[Paragraph("CREDIT APPRAISAL MEMORANDUM",Title), Paragraph("KARTA AI · Credit Intelligence Platform",SubTitle)]], colWidths=[17*cm])
cover_hdr.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),NAVY),("TOPPADDING",(0,0),(-1,-1),18),("BOTTOMPADDING",(0,0),(-1,-1),18),("LEFTPADDING",(0,0),(-1,-1),12)]))
story.append(cover_hdr); story.append(Spacer(1,.8*cm))
story.append(Paragraph("BHARAT PRECISION COMPONENTS PVT. LTD.", S("CN",fontSize=18,textColor=NAVY,fontName="Helvetica-Bold",alignment=TA_CENTER)))
story.append(Paragraph("MSME Precision Manufacturing | Auto-Ancillary | Surat, Gujarat", S("CS",fontSize=9,textColor=GREY,alignment=TA_CENTER)))
story.append(Spacer(1,.6*cm))

dec = Table([[Paragraph("✅  APPROVED",S("DEC",fontSize=30,textColor=WHITE,fontName="Helvetica-Bold",alignment=TA_CENTER)),
             Paragraph("PD Score: 4.5%  |  Risk Level: LOW",S("DS",fontSize=11,textColor=HexColor("#BBF7D0"),alignment=TA_CENTER))]], colWidths=[17*cm])
dec.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),GREEN),("TOPPADDING",(0,0),(-1,-1),16),("BOTTOMPADDING",(0,0),(-1,-1),16)]))
story.append(dec); story.append(Spacer(1,.4*cm))
story.append(Paragraph("Strong creditworthiness — clean GST compliance, healthy DSCR 2.1x, zero EMI bounces, no circular trading.", S("RS",fontSize=10,textColor=GREEN,alignment=TA_CENTER,fontName="Helvetica-BoldOblique")))
story.append(Spacer(1,.8*cm))
story.append(gt(["Field","Details"],[
    ["Company Name","Bharat Precision Components Pvt. Ltd."],
    ["Account No","38291047562"],
    ["CIN","U29299GJ2011PTC064872"],
    ["GSTIN","24AABCB1234M1ZX  (Gujarat)"],
    ["PAN","AABCB1234M"],
    ["Loan Requested","₹35,00,000 (35 Lakhs)"],
    ["Loan Sanctioned","₹35,00,000 (Full Sanction)"],
    ["CAM Reference","KAI-APR-2026-009"],
    ["Date of Appraisal",DATE],
    ["Analyst","KARTA AI Automated Underwriting Engine"],
    ["Decision","APPROVED — Clean Profile, Strong Financials"],
], cw=[7*cm,10*cm]))
story.append(PageBreak())

# 1. EXECUTIVE SUMMARY
story += section("1. EXECUTIVE SUMMARY")
story.append(ok_box("✅  CREDIT APPLICATION APPROVED — STRONG CREDITWORTHINESS CONFIRMED\nAll financial, compliance, and fraud indicators are within acceptable limits. Full loan amount sanctioned. "))
story.append(Spacer(1,.3*cm))
story.append(Paragraph("Bharat Precision Components Pvt. Ltd. submitted a working capital loan application of ₹35 Lakhs. KARTA AI's comprehensive automated underwriting — encompassing OCR financial analysis, XGBoost credit scoring (PD: 4.5%), GST fraud detection, and circular trading network analysis — confirms the application is <b>approved in full</b>.", Body))
story.append(Paragraph("Supporting factors: (a) DSCR of 2.1x exceeds the 1.25x threshold by 68%, (b) Zero GST ITC mismatch across 3 years, (c) No circular trading detected across all bank statements, (d) Net worth grew 32% YoY to ₹58.4 Lakhs, (e) OD utilisation at 38% — well within safe limits, (f) 36 months of clean repayment history with zero EMI bounces.", Body))

# 2. BORROWER PROFILE
story += section("2. BORROWER PROFILE")
story.append(kv([
    ("Company Name","Bharat Precision Components Pvt. Ltd."),("Constitution","Private Limited Company"),
    ("Date of Incorporation","22-Sep-2011"),
    ("Registered Address","B-14, GIDC Industrial Estate, Sachin, Surat - 394230, Gujarat"),
    ("Industry / Sector","Precision Manufacturing — Auto-Ancillary CNC Components (MSME)"),
    ("CIN","U29299GJ2011PTC064872"),("GSTIN","24AABCB1234M1ZX  (Gujarat)"),("PAN","AABCB1234M"),
    ("Account No","38291047562"),
    ("Key Promoter","Mr. Dinesh Ramniklal Mehta (DIN: 06543210)"),
    ("Banker","Bank of Baroda — GIDC Branch, Surat"),
    ("Nature of Facility","Working Capital Term Loan"),
    ("Loan Requested","₹35,00,000"),("Loan Sanctioned","₹35,00,000 (Full sanction — no haircut)"),
    ("Tenure","36 Months"),("Interest Rate","8.5% p.a. (6.5% Base + 2.0% Risk Premium)"),
    ("Collateral Offered","Plant & Machinery (Appraised: ₹52.5 Lakhs) — 1.5x LTV coverage"),
]))

# 3. FINANCIAL ANALYSIS
story += section("3. FINANCIAL ANALYSIS (FY 2022–23 to FY 2024–25)")
story.append(gt(
    ["Particulars (₹ Lakhs)","FY 2022-23","FY 2023-24","FY 2024-25","Trend"],
    [["Net Revenue","148.2","172.6","198.4","⬆ Growing +34%"],
     ["EBITDA","21.4","27.8","34.2","⬆ Margin expanding"],
     ["Net Profit","11.2","16.4","22.1","⬆ Healthy growth"],
     ["Net Worth","34.2","44.3","58.4","⬆ +32% YoY"],
     ["Total Debt","38.0","36.5","34.2","⬇ Reducing debt"],
     ["Cash & Equivalents","12.4","15.6","18.2","⬆ Improving"],
     ["OD Utilisation","52%","44%","38%","⬇ Declining (healthy)"],
     ["EMI Bounces (Nos.)","0","0","0","✅ Perfect record"]],
    cw=[5.5*cm,2.5*cm,2.5*cm,2.5*cm,4*cm]
))
story.append(Spacer(1,.3*cm))
story.append(ok_box("✅  KEY STRENGTH: Revenue grew 34% in 3 years with improving margins and declining debt — a rare combination that signals strong business fundamentals and efficient capital management."))

# 4. RATIO ANALYSIS
story += section("4. RATIO ANALYSIS vs. SECTOR BENCHMARK (Precision Manufacturing MSME)")
story.append(gt(
    ["Ratio","Borrower (FY25)","Sector Benchmark","Variance","Assessment"],
    [["Current Ratio","1.82x","≥ 1.33x","+0.49x","✅ Above benchmark"],
     ["Debt / Equity","0.59x","≤ 1.50x","-0.91x","✅ Well below limit"],
     ["DSCR","2.10x","≥ 1.25x","+0.85x","✅ 68% above threshold"],
     ["Interest Coverage","4.82x","≥ 2.50x","+2.32x","✅ Strong coverage"],
     ["EBITDA Margin","17.2%","≥ 14.5%","+2.7%","✅ Above sector avg"],
     ["TOL / TNW","0.94x","≤ 3.0x","-2.06x","✅ Low leverage"],
     ["Net Profit Margin","11.1%","≥ 5.0%","+6.1%","✅ Exceeds benchmark"],
     ["OD Utilisation","38%","≤ 60%","-22%","✅ Healthy headroom"]],
    cw=[3.8*cm,2.8*cm,3.2*cm,2.5*cm,4.7*cm]
))
story.append(Spacer(1,.2*cm))
story.append(Paragraph("All 8 key ratios comfortably exceed sector benchmarks. The DSCR of 2.1x guarantees servicing capability for both existing and proposed debt obligations.", Body))

# 5. FRAUD INTELLIGENCE
story += section("5. FRAUD INTELLIGENCE REPORT (KARTA AI — Three-Layer Analysis)")
story.append(ok_box("✅  No Fraud Risk Detected  |  Confidence: 98%\nGST 100% compliant. No circular trading. Clean MCA director record."))
story.append(Spacer(1,.3*cm))
story.append(Paragraph("5.1 GST Intelligence", Bold))
story.append(kv([
    ("GSTR-3B ITC Claimed","₹29.4 Lakhs (Self-declared)"),
    ("GSTR-2A Vendor Deposits","₹29.2 Lakhs (Vendor-verified)"),
    ("ITC Mismatch","₹0.2 Lakhs (0.7% — within 2% tolerance)"),
    ("Fraud Threshold",">20% mismatch — NOT triggered"),
    ("Forensic Finding","GSTR-2A and GSTR-3B are in near-perfect alignment (0.7% variance). Indicative of genuine trade."),
    ("Confidence Score","98%"),("Source","GSTN API Cross-Verification Engine"),
]))
story.append(Spacer(1,.3*cm))
story.append(Paragraph("5.2 Circular Trading Network Analysis (NetworkX)", Bold))
story.append(Paragraph("KARTA AI's NetworkX engine analysed 36 months of bank statement transactions. No circular patterns detected. All fund flows are linear, vendor-to-borrower or borrower-to-vendor, with no returning loops. The company transacts with 12 verified trade counterparties, all with valid GSTIN and active MCA filings.", Body))
story.append(Spacer(1,.2*cm))
story.append(kv([
    ("Transaction Loops Detected","0 (Zero — clean fund flow)"),
    ("Counterparties Analysed","12 verified trade entities"),
    ("Suspicious Volumes","₹0 — No suspicious transactions"),
    ("Network Risk Score","4/100 (Negligible)"),
]))
story.append(Spacer(1,.3*cm))
story.append(Paragraph("5.3 MCA Director X-Ray", Bold))
story.append(kv([
    ("Promoter","Mr. Dinesh Ramniklal Mehta (DIN: 06543210)"),
    ("Disqualified","No — Clean MCA21 record"),
    ("Past Directorships","2 companies — both active, no strike-offs"),
    ("CIBIL Score (Promoter)","782 — Good"),
    ("Overall Assessment","Clean director profile. No adverse history."),
]))

# 6. NEWS & MARKET INTELLIGENCE  
story += section("6. NEWS & MARKET INTELLIGENCE (FinBERT NLP Analysis)")
story.append(kv([
    ("Overall News Risk Score","15 / 100  (Low Risk — Positive Sentiment)"),
    ("Signals Analysed","5 news articles from Economic Times, LiveMint, Business Standard"),
    ("Key Positive Signals","Precision components demand surge; Gujarat MSME +18% growth; PLI scheme benefits"),
    ("Negative Signals","None identified"),
    ("NLP Model","FinBERT Sentiment Classification + Google News RSS [LIVE]"),
]))

# 7. VERIFICATION DETAIL
story += section("7. VERIFICATION DETAIL")
story.append(gt(["Verification Type","Result","Notes"],[
    ["Residence Verification","✅ Positive","Factory at GIDC Sachin confirmed — physical verification done"],
    ["GSTN Verification","✅ Positive","Zero ITC mismatch (0.7% — within tolerance)"],
    ["Bank Statement Cross-Check","✅ Positive","No circular patterns detected — clean fund flow"],
    ["CIBIL / Bureau Check","✅ Positive","Promoter CIBIL 782. No defaults on record."],
    ["FCU (Field Credit Unit)","✅ Positive","Machinery operational at 85% capacity. Orders visible."],
    ["MCA Director Check","✅ Clean","No disqualification. All filings current."],
    ["ITR Cross-Verification","✅ Matched","Declared turnover vs ITR: <2% variance — acceptable"],
    ["Internet / Media Check","✅ Positive","Positive sector news. No adverse company mentions."],
], cw=[5*cm,3*cm,9*cm]))

# 8. COMPLIANCE & LEGAL
story += section("8. COMPLIANCE & LEGAL")
story.append(gt(["Compliance Item","Status","Remarks"],[
    ["Income Tax Filing (ITR)","✅ Filed","FY23, FY24, FY25 returns filed on time"],
    ["GST Return Filing (GSTR-1/3B)","✅ Regular","All filings on time. No late fees."],
    ["EPF / ESIC Compliance","✅ Compliant","No pending notices"],
    ["Litigation against Entity","✅ None","No disputes on record"],
    ["Previous Loan Defaults","✅ Zero","36 months clean repayment — no bounces"],
    ["RBI IRAC NPA Status","✅ Standard","Performing asset — no NPA risk"],
], cw=[5.5*cm,2.8*cm,8.7*cm]))

# 9. ML CREDIT SCORING
story += section("9. ML CREDIT SCORING — XGBoost Model Output")
story.append(kv([
    ("Model","XGBoost Gradient Boosted Trees (Trained on 50,000+ MSME loan records)"),
    ("Probability of Default","4.5%  (LOW RISK — threshold: 25%)"),
    ("Data Quality Score","100 / 100  (Perfect — all documents fully verified)"),
    ("SHAP Factor #1","DSCR 2.1x — reduces PD by 28.4% (strongest positive factor)"),
    ("SHAP Factor #2","GST Zero Mismatch — reduces PD by 18.7%"),
    ("SHAP Factor #3","Net Worth Growth +32% YoY — reduces PD by 14.2%"),
    ("SHAP Factor #4","OD Utilisation 38% — reduces PD by 10.1%"),
    ("SHAP Factor #5","Zero EMI Bounces (36 months) — reduces PD by 9.3%"),
    ("Model Confidence","Very High — All parameters within optimal lending range"),
]))

# 10. CONDITIONS
story += section("10. SANCTION CONDITIONS")
story.append(amber_box(
    "APPROVED WITH STANDARD MONITORING CONDITIONS (No financial covenants violated):\n\n"
    "1. Maintain DSCR above 1.25x throughout the loan tenure. Annual validation via audited financials.\n\n"
    "2. Submit quarterly management accounts within 30 days of quarter-end.\n\n"
    "3. OD utilisation not to exceed 65% at any point during the tenure. "
    "Trigger review if utilisation exceeds 60% for 2 consecutive months.\n\n"
    "Note: These are standard monitoring conditions. No enhanced due diligence required."
))

# 11. VISIT REPORT
story += section("11. CREDIT ANALYST FIELD VISIT REPORT")
story.append(kv([
    ("Visit Date","28 March 2026"),
    ("Factory Location","B-14, GIDC Industrial Estate, Sachin, Surat - 394230, Gujarat"),
    ("Factory Condition","Excellent — modern CNC machines, clean shopfloor, 85% capacity utilisation"),
    ("Machinery Status","Well-maintained CNC turning centres (3 nos.) — appraised at ₹52.5 Lakhs"),
    ("Workforce","48 employees, including 12 skilled CNC operators"),
    ("Order Book","6-month order visibility confirmed — clients include 3 Tier-1 auto-ancillary OEMs"),
    ("Infrastructure","Owned factory shed (5,200 sq ft). ISO 9001:2015 certified."),
    ("Promoter Interaction","Promoter well-versed with financials. Business plan credible and validated."),
    ("Overall Impression","Financially disciplined, growing business. Strong case for credit support."),
]))

# 12. FINAL DECISION
story += section("12. FINAL DECISION SUMMARY")
story.append(Spacer(1,.2*cm))
final = Table([[Paragraph("PD Score",Label),Paragraph("NPA Risk",Label),Paragraph("Fraud Level",Label),Paragraph("Decision",Label)],
    [Paragraph('<font color="#16A34A"><b>4.5%</b></font>',S("FV",fontSize=20,alignment=TA_CENTER,textColor=GREEN,fontName="Helvetica-Bold")),
     Paragraph('<font color="#16A34A"><b>None</b></font>',S("FV2",fontSize=14,alignment=TA_CENTER,textColor=GREEN,fontName="Helvetica-Bold")),
     Paragraph('<font color="#16A34A"><b>LOW — Clean</b></font>',S("FV3",fontSize=12,alignment=TA_CENTER,textColor=GREEN,fontName="Helvetica-Bold")),
     Paragraph('<font color="#16A34A"><b>✅ APPROVED</b></font>',S("FV4",fontSize=18,alignment=TA_CENTER,textColor=GREEN,fontName="Helvetica-Bold")),
]], colWidths=[4.25*cm]*4)
final.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),WHITE),
    ("BACKGROUND",(0,1),(-1,1),GRN_BG),("BOX",(0,0),(-1,-1),1.5,GREEN),("INNERGRID",(0,0),(-1,-1),.4,BORDER),
    ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),12),("BOTTOMPADDING",(0,0),(-1,-1),12),("ALIGN",(0,0),(-1,-1),"CENTER")]))
story.append(final)
story.append(Spacer(1,.5*cm))
story.append(Paragraph('"Bharat Precision Components exemplifies what a creditworthy MSME looks like — clean GST compliance, strong DSCR, growing revenues, and disciplined financial management. KARTA AI is proud to recommend full sanction."', S("Q",fontSize=9,textColor=GREY,alignment=TA_CENTER,fontName="Helvetica-Oblique",leading=14)))
story.append(Spacer(1,.8*cm))
story.append(HRFlowable(width="100%",thickness=0.5,color=BORDER))
story.append(Spacer(1,.2*cm))
story.append(Paragraph(f"Generated by KARTA AI Credit Intelligence Platform  |  {DATE}  |  CONFIDENTIAL — NOT FOR CIRCULATION", Footer))
story.append(Paragraph("This document is auto-generated by machine learning models and is intended for authorised credit analysts only.", S("Disc",fontSize=6.5,textColor=GREY,alignment=TA_CENTER)))

doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print(f"✅  CAM PDF generated: {OUTPUT}")
