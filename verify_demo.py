import sys
sys.path.append('.')
from services.ocr_service import extract_financial_data
from services.scoring_service import calculate_credit_score

def test_company(name, pdf_path, fraud_flag, news_score, loan_amt):
    print(f"\n--- Testing: {name} ---")
    r = extract_financial_data([pdf_path])
    d = calculate_credit_score(r, fraud_flag, news_score, loan_amt)
    print(f"  PD       : {d.get('probability_of_default')}%")
    print(f"  DECISION : {d.get('decision')}")
    print(f"  LOAN     : Rs. {d.get('recommended_loan_amount'):,}")

test_company("HORIZON METALS (CLEAN)", "demo_docs/horizon_metals_balance_sheet.pdf", "LOW", 10.0, 5000000.0)
test_company("ZENITH TRADING (FRAUD)", "demo_docs/zenith_trading_balance_sheet.pdf", "HIGH", 85.0, 25000000.0)
