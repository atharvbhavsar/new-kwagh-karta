import sys
sys.path.append('.')
import json
from services.ocr_service import extract_financial_data

with open('test_ocr_results.txt', 'w') as f:
    f.write("=" * 60 + "\n")
    f.write("TEST 1: Horizon Metals (CLEAN)\n")
    f.write("=" * 60 + "\n")
    r1 = extract_financial_data(['demo_docs/horizon_metals_balance_sheet.pdf'])
    for k, v in sorted(r1.items()):
        f.write(f"  {k:40s} = {v}\n")

    f.write("\n" + "=" * 60 + "\n")
    f.write("TEST 2: Zenith Trading (FRAUD)\n")
    f.write("=" * 60 + "\n")
    r2 = extract_financial_data(['demo_docs/zenith_trading_balance_sheet.pdf'])
    for k, v in sorted(r2.items()):
        f.write(f"  {k:40s} = {v}\n")

print("Results written to test_ocr_results.txt")
