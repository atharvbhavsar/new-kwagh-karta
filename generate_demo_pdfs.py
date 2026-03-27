"""
Generate Demo PDFs for Karta AI Hackathon Demo
- Document Set 1: Horizon Metals Pvt Ltd (CLEAN → APPROVE)
- Document Set 2: Zenith Trading & Logistics LLP (FRAUD → REJECT)
"""
import os
from fpdf import FPDF

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "demo_docs")
os.makedirs(OUTPUT_DIR, exist_ok=True)


class StyledPDF(FPDF):
    def header(self):
        pass

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")


def add_title(pdf, title, subtitle=""):
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(28, 51, 91)
    pdf.cell(0, 12, title, ln=True, align="C")
    if subtitle:
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(100, 100, 100)
        pdf.cell(0, 7, subtitle, ln=True, align="C")
    pdf.ln(5)


def add_section(pdf, title):
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(28, 51, 91)
    pdf.cell(0, 9, title, ln=True)
    pdf.set_draw_color(28, 51, 91)
    pdf.line(pdf.get_x(), pdf.get_y(), pdf.get_x() + 190, pdf.get_y())
    pdf.ln(3)


def add_row(pdf, label, value, bold_value=False):
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(110, 7, f"  {label}", border=0)
    pdf.set_font("Helvetica", "B" if bold_value else "", 10)
    pdf.set_text_color(30, 30, 30)
    pdf.cell(80, 7, str(value), border=0, ln=True, align="R")


def add_table_header(pdf, cols):
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_fill_color(28, 51, 91)
    pdf.set_text_color(255, 255, 255)
    widths = [190 // len(cols)] * len(cols)
    for i, col in enumerate(cols):
        pdf.cell(widths[i], 8, col, border=1, fill=True, align="C")
    pdf.ln()


def add_table_row(pdf, vals, highlight=False):
    pdf.set_font("Helvetica", "", 9)
    if highlight:
        pdf.set_fill_color(255, 230, 230)
        pdf.set_text_color(180, 0, 0)
    else:
        pdf.set_fill_color(248, 250, 252)
        pdf.set_text_color(40, 40, 40)
    widths = [190 // len(vals)] * len(vals)
    for i, v in enumerate(vals):
        pdf.cell(widths[i], 7, str(v), border=1, fill=highlight, align="C" if i > 0 else "L")
    pdf.ln()


# ============================================================
# DOCUMENT SET 1: HORIZON METALS (CLEAN → APPROVE)
# ============================================================

def generate_horizon_balance_sheet():
    pdf = StyledPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # Page 1
    pdf.add_page()
    add_title(pdf, "HORIZON METALS PRIVATE LIMITED", "CIN: U27100MH2016PTC288491 | GSTIN: 27AADCH1569R1ZV")
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(28, 51, 91)
    pdf.cell(0, 10, "Audited Financial Statements - FY 2023-24", ln=True, align="C")
    pdf.ln(3)

    add_section(pdf, "Statement of Profit & Loss")
    add_row(pdf, "Revenue from Operations (Net Sales)", "8,54,20,000", True)
    add_row(pdf, "Other Income", "12,60,000")
    add_row(pdf, "Total Income", "8,66,80,000", True)
    pdf.ln(3)
    add_row(pdf, "Cost of Goods Sold (COGS)", "5,12,50,000")
    add_row(pdf, "Employee Benefit Expenses", "85,00,000")
    add_row(pdf, "Other Expenses", "1,14,20,000")
    add_row(pdf, "Total Expenses", "7,11,70,000")
    pdf.ln(3)
    add_row(pdf, "EBITDA", "1,55,10,000", True)
    add_row(pdf, "EBITDA Margin (%)", "18.1%", True)
    add_row(pdf, "Depreciation & Amortization", "18,00,000")
    add_row(pdf, "EBIT (Operating Profit)", "1,37,10,000")
    add_row(pdf, "Finance Costs (Interest Paid)", "12,00,000")
    add_row(pdf, "Profit Before Tax (PBT)", "1,25,10,000")
    add_row(pdf, "Tax Expense (@ 25.17%)", "40,60,000")
    add_row(pdf, "Net Profit After Tax (PAT)", "84,50,000", True)

    pdf.ln(8)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 6, "As per our report of even date attached.", ln=True)
    pdf.cell(0, 6, "For S.K. Associates, Chartered Accountants", ln=True)
    pdf.cell(0, 6, "Firm Registration No: 118290W", ln=True)
    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 6, "Sd/- CA Suresh Kumar Agarwal", ln=True)
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 6, "Partner | Membership No: 042819", ln=True)
    pdf.cell(0, 6, "Place: Mumbai | Date: 30th June 2024", ln=True)

    # Page 2 - Balance Sheet
    pdf.add_page()
    add_title(pdf, "HORIZON METALS PRIVATE LIMITED", "Balance Sheet as at 31st March 2024")

    add_section(pdf, "ASSETS")
    add_row(pdf, "Non-Current Assets", "")
    add_row(pdf, "  Property, Plant & Equipment", "1,85,00,000")
    add_row(pdf, "  Intangible Assets", "12,00,000")
    add_row(pdf, "  Long-term Investments", "25,00,000")
    add_row(pdf, "Total Non-Current Assets", "2,22,00,000", True)
    pdf.ln(2)
    add_row(pdf, "Current Assets", "")
    add_row(pdf, "  Inventories", "1,20,00,000")
    add_row(pdf, "  Trade Receivables (Debtors)", "85,00,000")
    add_row(pdf, "  Cash and Cash Equivalents", "40,00,000")
    add_row(pdf, "Total Current Assets", "2,45,00,000", True)
    pdf.ln(2)
    add_row(pdf, "Total Assets", "4,67,00,000", True)

    pdf.ln(5)
    add_section(pdf, "EQUITY & LIABILITIES")
    add_row(pdf, "Share Capital", "1,00,00,000")
    add_row(pdf, "Reserves & Surplus", "2,10,00,000")
    add_row(pdf, "Total Equity (Net Worth)", "3,10,00,000", True)
    pdf.ln(2)
    add_row(pdf, "Non-Current Liabilities", "")
    add_row(pdf, "  Long-term Borrowings", "42,00,000")
    add_row(pdf, "Total Non-Current Liabilities", "42,00,000")
    pdf.ln(2)
    add_row(pdf, "Current Liabilities", "")
    add_row(pdf, "  Trade Payables (Creditors)", "90,00,000")
    add_row(pdf, "  Short-term Borrowings", "25,00,000")
    add_row(pdf, "Total Current Liabilities", "1,15,00,000", True)
    pdf.ln(2)
    add_row(pdf, "Total Equity & Liabilities", "4,67,00,000", True)

    pdf.ln(8)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 6, "For and on behalf of the Board of Directors", ln=True)
    pdf.cell(0, 6, "Sd/- Rakesh Sharma (DIN: 03920188) - Managing Director", ln=True)
    pdf.cell(0, 6, "Sd/- Meena Sharma (DIN: 04829100) - Director", ln=True)
    pdf.cell(0, 6, "Sd/- CA Suresh Kumar Agarwal - S.K. Associates, Chartered Accountants", ln=True)

    path = os.path.join(OUTPUT_DIR, "horizon_metals_balance_sheet.pdf")
    pdf.output(path)
    print(f"  [OK] {path}")


def generate_horizon_bank_statement():
    pdf = StyledPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    pdf.add_page()
    # HDFC header
    pdf.set_fill_color(0, 48, 135)
    pdf.rect(0, 0, 210, 30, "F")
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(8)
    pdf.cell(0, 10, "HDFC BANK", align="C", ln=True)
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Account Statement - Current Account", align="C", ln=True)
    pdf.ln(10)

    pdf.set_text_color(40, 40, 40)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(95, 6, "Account Holder: HORIZON METALS PRIVATE LIMITED", ln=False)
    pdf.cell(95, 6, "Branch: Andheri West, Mumbai", ln=True, align="R")
    pdf.cell(95, 6, "Account No: 50100289456321", ln=False)
    pdf.cell(95, 6, "IFSC: HDFC0001234", ln=True, align="R")
    pdf.cell(95, 6, "Statement Period: 01-Mar-2024 to 31-May-2024", ln=True)
    pdf.ln(5)

    add_section(pdf, "Statement of Account")
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, f"Opening Balance (01-Mar-2024): Rs. 38,45,200.00", ln=True)
    pdf.ln(3)

    cols = ["Date", "Description", "Debit (Dr)", "Credit (Cr)", "Balance"]
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_fill_color(28, 51, 91)
    pdf.set_text_color(255, 255, 255)
    w = [22, 72, 30, 30, 36]
    for i, c in enumerate(cols):
        pdf.cell(w[i], 7, c, border=1, fill=True, align="C")
    pdf.ln()

    transactions = [
        ("01-Mar", "NEFT-Tata Motors Ltd", "", "15,00,000", "53,45,200"),
        ("03-Mar", "Salary Payout - Mar 2024", "7,50,000", "", "45,95,200"),
        ("05-Mar", "NEFT-Kumar Enterprises", "", "3,20,000", "49,15,200"),
        ("08-Mar", "NEFT-Raj Steel Traders", "", "2,45,000", "51,60,200"),
        ("10-Mar", "Vendor Payment-Raw Steel", "8,50,000", "", "43,10,200"),
        ("12-Mar", "RTGS-Mahindra & Mahindra", "", "22,00,000", "65,10,200"),
        ("15-Mar", "GST Payment-Mar 2024", "4,12,000", "", "60,98,200"),
        ("18-Mar", "NEFT-ABC Components", "", "1,85,000", "62,83,200"),
        ("22-Mar", "Electricity Bill-MSEDCL", "1,20,000", "", "61,63,200"),
        ("25-Mar", "NEFT-Patel Alloys", "", "2,10,000", "63,73,200"),
        ("28-Mar", "Office Rent Payment", "2,50,000", "", "61,23,200"),
        ("01-Apr", "Salary Payout - Apr 2024", "7,50,000", "", "53,73,200"),
        ("04-Apr", "NEFT-Sundaram Fasteners", "", "4,50,000", "58,23,200"),
        ("08-Apr", "NEFT-LG Electronics", "", "1,95,000", "60,18,200"),
        ("12-Apr", "Vendor Payment-Logistics", "3,20,000", "", "56,98,200"),
        ("15-Apr", "NEFT-Godrej Industries", "", "3,80,000", "60,78,200"),
        ("20-Apr", "Insurance Premium", "1,85,000", "", "58,93,200"),
        ("25-Apr", "NEFT-Bharat Forge", "", "2,60,000", "61,53,200"),
        ("01-May", "Salary Payout - May 2024", "7,50,000", "", "54,03,200"),
        ("05-May", "NEFT-Tata Motors Ltd", "", "12,00,000", "66,03,200"),
        ("10-May", "Raw Material Purchase", "9,80,000", "", "56,23,200"),
        ("15-May", "NEFT-Ashok Leyland", "", "5,40,000", "61,63,200"),
        ("20-May", "Transport & Freight", "2,15,000", "", "59,48,200"),
        ("25-May", "NEFT-Various Dealers", "", "1,80,000", "61,28,200"),
        ("28-May", "Professional Fees", "85,000", "", "60,43,200"),
        ("31-May", "Interest Credit-FD", "", "1,72,600", "62,15,800"),
    ]

    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(40, 40, 40)
    alt = False
    for txn in transactions:
        if alt:
            pdf.set_fill_color(245, 247, 250)
        else:
            pdf.set_fill_color(255, 255, 255)
        for i, v in enumerate(txn):
            pdf.cell(w[i], 6, v, border=1, fill=True, align="R" if i >= 2 else "L")
        pdf.ln()
        alt = not alt

    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "Closing Balance (31-May-2024): Rs. 42,15,800.00", ln=True)
    pdf.cell(0, 7, "Total Credits in Period: Rs. 2,85,10,000.00", ln=True)

    pdf.ln(8)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(120, 120, 120)
    pdf.cell(0, 5, "This is a system generated statement and does not require signature.", ln=True)
    pdf.cell(0, 5, "HDFC Bank Limited, Regd. Office: HDFC Bank House, Senapati Bapat Marg, Lower Parel, Mumbai - 400013", ln=True)

    path = os.path.join(OUTPUT_DIR, "horizon_metals_bank_statement.pdf")
    pdf.output(path)
    print(f"  [OK] {path}")


def generate_horizon_gst():
    pdf = StyledPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    pdf.add_page()
    # GST Portal header
    pdf.set_fill_color(3, 78, 162)
    pdf.rect(0, 0, 210, 25, "F")
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(6)
    pdf.cell(0, 10, "Goods and Services Tax - GSTR-3B / GSTR-2A Summary", align="C", ln=True)
    pdf.ln(10)

    pdf.set_text_color(40, 40, 40)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(95, 6, "Legal Name: HORIZON METALS PRIVATE LIMITED", ln=False)
    pdf.cell(95, 6, "Return Period: FY 2023-24", ln=True, align="R")
    pdf.cell(95, 6, "GSTIN: 27AADCH1569R1ZV", ln=False)
    pdf.cell(95, 6, "Status: Filed On Time", ln=True, align="R")
    pdf.ln(8)

    add_section(pdf, "GSTR-3B Summary - Outward Supplies")
    add_row(pdf, "Total Outward Supplies (Sales/Turnover)", "8,54,20,000", True)
    add_row(pdf, "  Taxable Outward Supplies", "8,54,20,000")
    add_row(pdf, "  Exempt / Nil-rated Supplies", "0")
    add_row(pdf, "Tax Liability - CGST", "46,12,500")
    add_row(pdf, "Tax Liability - SGST", "46,12,500")
    add_row(pdf, "Tax Liability - IGST", "0")
    add_row(pdf, "Total Tax Liability", "92,25,000", True)
    pdf.ln(5)

    add_section(pdf, "Input Tax Credit (ITC) - GSTR-3B vs GSTR-2A Reconciliation")
    add_row(pdf, "Total ITC Claimed (as per GSTR-3B)", "92,25,000", True)
    add_row(pdf, "Total ITC Available (as per GSTR-2A - Vendor Declared)", "93,10,000", True)
    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(0, 128, 0)
    pdf.cell(110, 8, "  ITC Mismatch")
    pdf.cell(80, 8, "-85,000 (SAFE)", align="R", ln=True)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(0, 100, 0)
    pdf.cell(0, 6, "  Note: Company claimed LESS ITC than vendor-declared amount. No fraud risk.", ln=True)
    pdf.ln(5)

    add_section(pdf, "GSTR-2A - Top Vendor Declarations")

    cols = ["Vendor GSTIN", "Vendor Name", "ITC Declared"]
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_fill_color(3, 78, 162)
    pdf.set_text_color(255, 255, 255)
    cw = [55, 80, 55]
    for i, c in enumerate(cols):
        pdf.cell(cw[i], 7, c, border=1, fill=True, align="C")
    pdf.ln()

    vendors = [
        ("27AAACT2727Q1ZZ", "Tata Steel Limited", "28,50,000"),
        ("27AABCM7895R1ZP", "Mahindra & Mahindra Ltd", "18,20,000"),
        ("27AAACR5055K1ZP", "Reliance Industries Ltd", "15,80,000"),
        ("27AADCS8019R1ZB", "Sundaram Fasteners Ltd", "12,40,000"),
        ("27AAACG1314H1ZI", "Godrej Industries Ltd", "8,90,000"),
        ("27AABCB1263R1ZN", "Bharat Forge Limited", "5,80,000"),
        ("27AAACK3040H1ZV", "Kumar Enterprises", "3,50,000"),
    ]

    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(40, 40, 40)
    for v in vendors:
        for i, val in enumerate(v):
            pdf.cell(cw[i], 6, val, border=1, align="C" if i != 1 else "L")
        pdf.ln()

    pdf.ln(5)
    add_section(pdf, "Filing Status")
    add_row(pdf, "All 12 Monthly Returns (GSTR-3B)", "Filed On Time")
    add_row(pdf, "Annual Return (GSTR-9)", "Filed")
    add_row(pdf, "Late Fees / Penalties", "NIL")
    add_row(pdf, "Compliance Rating", "EXCELLENT")

    pdf.ln(8)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(120, 120, 120)
    pdf.cell(0, 5, "Downloaded from GST Portal (www.gst.gov.in) on 15-Jun-2024", ln=True)

    path = os.path.join(OUTPUT_DIR, "horizon_metals_gst_filing.pdf")
    pdf.output(path)
    print(f"  [OK] {path}")


# ============================================================
# DOCUMENT SET 2: ZENITH TRADING (FRAUD → REJECT)
# ============================================================

def generate_zenith_balance_sheet():
    pdf = StyledPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    pdf.add_page()
    # Deliberately less professional
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 10, "ZENITH TRADING & LOGISTICS LLP", ln=True, align="C")
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 6, "CIN: U63030DL2019LLP091222 | GSTIN: 07AAZCZ8819Q1ZP", ln=True, align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 8, "Financial Statements - FY 2023-24", ln=True, align="C")
    pdf.ln(5)

    add_section(pdf, "Profit & Loss Statement")
    add_row(pdf, "Revenue from Operations", "14,20,50,000", True)
    add_row(pdf, "Other Income", "8,50,000")
    add_row(pdf, "Total Income", "14,29,00,000")
    pdf.ln(2)
    add_row(pdf, "Cost of Goods Sold (COGS)", "13,10,00,000")
    add_row(pdf, "Employee Benefit Expenses", "32,00,000")
    add_row(pdf, "Other Expenses", "22,00,000")
    add_row(pdf, "Total Expenses", "13,64,00,000")
    pdf.ln(2)
    add_row(pdf, "EBITDA", "65,00,000", True)
    add_row(pdf, "EBITDA Margin (%)", "4.5%")
    add_row(pdf, "Depreciation", "8,00,000")
    add_row(pdf, "Finance Costs (Interest Paid)", "45,00,000")
    add_row(pdf, "Profit Before Tax", "12,00,000")
    add_row(pdf, "Tax Expense", "5,80,000")
    add_row(pdf, "Net Profit After Tax (PAT)", "6,20,000", True)

    pdf.ln(6)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, "Compiled by Management. [No CA Certification Attached]", ln=True)

    # Page 2 - Balance Sheet
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 10, "ZENITH TRADING & LOGISTICS LLP", ln=True, align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 7, "Balance Sheet as at 31st March 2024", ln=True, align="C")
    pdf.ln(5)

    add_section(pdf, "ASSETS")
    add_row(pdf, "Non-Current Assets", "")
    add_row(pdf, "  Property, Plant & Equipment", "15,00,000")
    add_row(pdf, "  Other Non-Current Assets", "5,00,000")
    add_row(pdf, "Total Non-Current Assets", "20,00,000")
    pdf.ln(2)
    add_row(pdf, "Current Assets", "")
    add_row(pdf, "  Inventories", "2,50,000")
    add_row(pdf, "  Trade Receivables (Debtors)", "1,05,00,000")
    add_row(pdf, "  Cash and Cash Equivalents", "2,50,000")
    add_row(pdf, "Total Current Assets", "1,10,00,000", True)
    pdf.ln(2)
    add_row(pdf, "Total Assets", "1,30,00,000", True)

    pdf.ln(5)
    add_section(pdf, "EQUITY & LIABILITIES")
    add_row(pdf, "Partner Capital", "10,00,000")
    add_row(pdf, "Reserves", "-15,00,000")
    add_row(pdf, "Total Equity (Net Worth)", "-5,00,000", True)
    pdf.ln(2)
    add_row(pdf, "Non-Current Liabilities", "")
    add_row(pdf, "  Long-term Borrowings", "50,00,000")
    add_row(pdf, "Total Non-Current Liabilities", "50,00,000")
    pdf.ln(2)
    add_row(pdf, "Current Liabilities", "")
    add_row(pdf, "  Trade Payables (Creditors)", "1,50,00,000")
    add_row(pdf, "  Short-term Borrowings", "35,00,000")
    add_row(pdf, "Total Current Liabilities", "1,85,00,000", True)
    pdf.ln(2)
    add_row(pdf, "Total Equity & Liabilities", "1,30,00,000")

    pdf.ln(6)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, "Sd/- Vikram Singh (DIN: 07882291) - Designated Partner", ln=True)
    pdf.cell(0, 6, "Sd/- Rohit Verma (DIN: 08912211) - Partner", ln=True)

    path = os.path.join(OUTPUT_DIR, "zenith_trading_balance_sheet.pdf")
    pdf.output(path)
    print(f"  [OK] {path}")


def generate_zenith_bank_statement():
    pdf = StyledPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    pdf.add_page()
    # ICICI header
    pdf.set_fill_color(243, 113, 33)
    pdf.rect(0, 0, 210, 28, "F")
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(6)
    pdf.cell(0, 10, "ICICI BANK", align="C", ln=True)
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, "Current Account Statement", align="C", ln=True)
    pdf.ln(10)

    pdf.set_text_color(40, 40, 40)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(95, 6, "Account Holder: ZENITH TRADING & LOGISTICS LLP", ln=False)
    pdf.cell(95, 6, "Branch: Connaught Place, New Delhi", ln=True, align="R")
    pdf.cell(95, 6, "Account No: 002805012819", ln=False)
    pdf.cell(95, 6, "IFSC: ICIC0000028", ln=True, align="R")
    pdf.cell(95, 6, "Statement Period: 01-Mar-2024 to 31-May-2024", ln=True)
    pdf.ln(5)

    add_section(pdf, "Transaction Details")
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 7, "Opening Balance (01-Mar-2024): Rs. 2,15,000.00", ln=True)
    pdf.ln(3)

    cols = ["Date", "Description", "Debit (Dr)", "Credit (Cr)", "Balance"]
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_fill_color(243, 113, 33)
    pdf.set_text_color(255, 255, 255)
    w = [22, 72, 30, 30, 36]
    for i, c in enumerate(cols):
        pdf.cell(w[i], 7, c, border=1, fill=True, align="C")
    pdf.ln()

    transactions = [
        ("02-Mar", "RTGS-Apex Shell Co Pvt Ltd", "", "1,50,00,000", "1,52,15,000", True),
        ("02-Mar", "RTGS-TO Nimbus Logistics LLP", "1,50,00,000", "", "2,15,000", True),
        ("05-Mar", "CASH WITHDRAWAL - SELF", "15,00,000", "", "-12,85,000", True),
        ("07-Mar", "NEFT-Misc Vendor Payment", "2,50,000", "", "-15,35,000"),
        ("10-Mar", "RTGS-Nimbus Logistics LLP", "", "80,00,000", "64,65,000", True),
        ("10-Mar", "RTGS-TO Apex Shell Co Pvt Ltd", "80,00,000", "", "-15,35,000", True),
        ("12-Mar", "EMI RETURN / BOUNCE CHARGE", "590", "", "-15,35,590", True),
        ("15-Mar", "NEFT-Small Customer Payment", "", "3,20,000", "-12,15,590"),
        ("18-Mar", "Salary Payout - Mar", "1,80,000", "", "-13,95,590"),
        ("22-Mar", "NEFT-ABC Traders Delhi", "", "2,50,000", "-11,45,590"),
        ("25-Mar", "RTGS-Apex Shell Co Pvt Ltd", "", "45,00,000", "33,54,410", True),
        ("25-Mar", "RTGS-TO Nimbus Logistics LLP", "45,00,000", "", "-11,45,590", True),
        ("28-Mar", "Rent Payment", "1,50,000", "", "-12,95,590"),
        ("01-Apr", "RTGS-Nimbus Logistics LLP", "", "35,00,000", "22,04,410", True),
        ("01-Apr", "RTGS-TO Apex Shell Co Pvt Ltd", "35,00,000", "", "-12,95,590", True),
        ("05-Apr", "CASH WITHDRAWAL - SELF", "5,00,000", "", "-17,95,590", True),
        ("10-Apr", "NEFT-XYZ Logistics", "", "4,80,000", "-13,15,590"),
        ("15-Apr", "Utility Bills + Office", "95,000", "", "-14,10,590"),
        ("20-Apr", "NEFT-Customer Collection", "", "8,50,000", "-5,60,590"),
        ("01-May", "Salary Payout - May", "1,80,000", "", "-7,40,590"),
        ("05-May", "NEFT-Small Collection", "", "2,10,000", "-5,30,590"),
        ("15-May", "CASH WITHDRAWAL - SELF", "3,00,000", "", "-8,30,590", True),
        ("25-May", "NEFT-Customer", "", "5,50,000", "-2,80,590"),
        ("31-May", "Interest Debit on OD", "4,65,410", "", "-1,85,000"),
    ]

    pdf.set_font("Helvetica", "", 8)
    for txn in transactions:
        highlight = len(txn) > 5 and txn[5]
        row = txn[:5]
        if highlight:
            pdf.set_text_color(180, 0, 0)
            pdf.set_fill_color(255, 235, 235)
        else:
            pdf.set_text_color(40, 40, 40)
            pdf.set_fill_color(255, 255, 255)
        for i, v in enumerate(row):
            pdf.cell(w[i], 6, v, border=1, fill=True, align="R" if i >= 2 else "L")
        pdf.ln()

    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(180, 0, 0)
    pdf.cell(0, 7, "Closing Balance (31-May-2024): Rs. 1,85,000.00", ln=True)
    pdf.set_text_color(40, 40, 40)
    pdf.set_font("Helvetica", "I", 9)
    pdf.cell(0, 6, "WARNING: Multiple same-day round-trip RTGS transfers detected.", ln=True)

    path = os.path.join(OUTPUT_DIR, "zenith_trading_bank_statement.pdf")
    pdf.output(path)
    print(f"  [OK] {path}")


def generate_zenith_gst():
    pdf = StyledPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    pdf.add_page()
    pdf.set_fill_color(3, 78, 162)
    pdf.rect(0, 0, 210, 25, "F")
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(6)
    pdf.cell(0, 10, "Goods and Services Tax - GSTR-3B / GSTR-2A Summary", align="C", ln=True)
    pdf.ln(10)

    pdf.set_text_color(40, 40, 40)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(95, 6, "Legal Name: ZENITH TRADING & LOGISTICS LLP", ln=False)
    pdf.cell(95, 6, "Return Period: FY 2023-24", ln=True, align="R")
    pdf.cell(95, 6, "GSTIN: 07AAZCZ8819Q1ZP", ln=False)
    pdf.cell(95, 6, "Status: Filed (Delayed - 4 Months Late)", ln=True, align="R")
    pdf.ln(8)

    add_section(pdf, "GSTR-3B Summary - Outward Supplies")
    add_row(pdf, "Total Outward Supplies (Sales/Turnover)", "6,50,00,000", True)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(180, 0, 0)
    pdf.cell(0, 6, "    ** ALERT: P&L reports Revenue as 14.2 Cr but GST shows only 6.5 Cr **", ln=True)
    pdf.set_text_color(40, 40, 40)
    add_row(pdf, "  Taxable Outward Supplies", "6,50,00,000")
    add_row(pdf, "Tax Liability - CGST", "32,50,000")
    add_row(pdf, "Tax Liability - SGST", "32,50,000")
    add_row(pdf, "Total Tax Liability", "65,00,000")
    pdf.ln(5)

    add_section(pdf, "Input Tax Credit (ITC) - GSTR-3B vs GSTR-2A Reconciliation")
    add_row(pdf, "Total ITC Claimed (as per GSTR-3B)", "1,85,50,000", True)
    add_row(pdf, "Total ITC Available (as per GSTR-2A - Vendor Declared)", "45,10,000", True)
    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(200, 0, 0)
    pdf.cell(110, 9, "  ITC MISMATCH")
    pdf.cell(80, 9, "1,40,40,000 (CRITICAL FRAUD)", align="R", ln=True)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(200, 0, 0)
    pdf.cell(0, 6, "  ALERT: Company claiming Rs 1.4 Crore in fake ITC from phantom vendors!", ln=True)
    pdf.cell(0, 6, "  Vendors have NOT declared matching invoices. Suspected fraudulent tax credits.", ln=True)
    pdf.ln(5)

    add_section(pdf, "GSTR-2A - Vendor Declarations vs Claims")
    cols = ["Vendor GSTIN", "Vendor Name", "ITC Declared", "ITC Claimed"]
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_fill_color(3, 78, 162)
    pdf.set_text_color(255, 255, 255)
    cw = [45, 55, 45, 45]
    for i, c in enumerate(cols):
        pdf.cell(cw[i], 7, c, border=1, fill=True, align="C")
    pdf.ln()

    vendors = [
        ("07AABCA9182J1ZQ", "Apex Shell Co Pvt Ltd", "12,00,000", "85,00,000", True),
        ("07AABCN7721K1ZP", "Nimbus Logistics LLP", "8,10,000", "52,50,000", True),
        ("07AAACT2727Q1ZZ", "Tata Steel Limited", "15,00,000", "15,00,000", False),
        ("07AABCR8199L1ZW", "Rohit Enterprises", "5,00,000", "18,00,000", True),
        ("07AADCS8019R1ZB", "Phantom Corp (Non-existent)", "0", "15,00,000", True),
        ("27AAACK3040H1ZV", "XYZ Traders", "5,00,000", "0", False),
    ]

    pdf.set_font("Helvetica", "", 8)
    for v in vendors:
        highlight = v[4]
        if highlight:
            pdf.set_text_color(180, 0, 0)
            pdf.set_fill_color(255, 230, 230)
        else:
            pdf.set_text_color(40, 40, 40)
            pdf.set_fill_color(255, 255, 255)
        for i, val in enumerate(v[:4]):
            pdf.cell(cw[i], 6, val, border=1, fill=True, align="C" if i != 1 else "L")
        pdf.ln()

    pdf.ln(5)
    add_section(pdf, "Filing Status")
    pdf.set_text_color(180, 0, 0)
    add_row(pdf, "Monthly Returns Filed On Time", "8 of 12 (4 Delayed)")
    add_row(pdf, "Annual Return (GSTR-9)", "NOT FILED")
    add_row(pdf, "Late Fees / Penalties", "Rs. 12,400")
    add_row(pdf, "Compliance Rating", "POOR")

    pdf.ln(6)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(120, 120, 120)
    pdf.cell(0, 5, "Downloaded from GST Portal (www.gst.gov.in) on 18-Jun-2024", ln=True)

    path = os.path.join(OUTPUT_DIR, "zenith_trading_gst_filing.pdf")
    pdf.output(path)
    print(f"  [OK] {path}")


# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print("\n=== Generating Karta AI Demo Documents ===\n")
    print("[1/6] Horizon Metals - Balance Sheet...")
    generate_horizon_balance_sheet()
    print("[2/6] Horizon Metals - Bank Statement...")
    generate_horizon_bank_statement()
    print("[3/6] Horizon Metals - GST Filing...")
    generate_horizon_gst()
    print("[4/6] Zenith Trading - Balance Sheet...")
    generate_zenith_balance_sheet()
    print("[5/6] Zenith Trading - Bank Statement...")
    generate_zenith_bank_statement()
    print("[6/6] Zenith Trading - GST Filing...")
    generate_zenith_gst()
    print(f"\n=== All 6 PDFs saved to: {OUTPUT_DIR} ===")
    print("\nUpload Instructions:")
    print("  APPROVE demo -> Use horizon_metals_*.pdf files")
    print("  REJECT  demo -> Use zenith_trading_*.pdf files")
