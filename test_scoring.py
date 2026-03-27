import sys
sys.path.append('.')
import json
from services.ocr_service import extract_financial_data
from services.scoring_service import calculate_credit_score

print("=" * 60)
print("TEST 1: Horizon Metals (CLEAN)")
print("=" * 60)
r1 = extract_financial_data(['demo_docs/horizon_metals_balance_sheet.pdf'])
decision1 = calculate_credit_score(r1, "LOW", 10.0, 5000000.0)
print("HORIZON DECISION:", decision1['decision'])
print("HORIZON PD:", decision1['probability_of_default'])

print("\n" + "=" * 60)
print("TEST 2: Zenith Trading (FRAUD)")
print("=" * 60)
r2 = extract_financial_data(['demo_docs/zenith_trading_balance_sheet.pdf'])
decision2 = calculate_credit_score(r2, "HIGH", 85.0, 25000000.0)
print("ZENITH DECISION:", decision2['decision'])
print("ZENITH PD:", decision2['probability_of_default'])
