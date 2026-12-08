import os, sys
sys.path.insert(0, 'backend')

from main import MasterInput
from core.engine import run_cma

# 1. Create a dummy input using the flat MasterInput model from main.py
inp = MasterInput()
inp.entrepreneur_name = "Verification User"
inp.business_name = "WC Verify Biz"
inp.industry = "manufacturing"
inp.stock_holding_days = 30
inp.debtor_days = 30
inp.creditor_days = 15
inp.cma_building_assets = 200000
inp.cma_machinery_assets = 300000
inp.project_cost_items = [
    {"code": 1, "particulars": "Land", "amount": 0},
    {"code": 2, "particulars": "Building", "amount": 200000},
    {"code": 3, "particulars": "Machinery", "amount": 300000},
    {"code": 4, "particulars": "Initial Expenses", "amount": 50000},
    {"code": 5, "particulars": "Working Capital", "amount": 100000},
]

# Convert Pydantic model to dict
data_dict = inp.model_dump()

# 2. Run calculations
cma_result = run_cma(data_dict)

# 3. Verify the reconciled values in JSON first
wc_req = cma_result.get("input_working_capital")
wc_loan = cma_result.get("working_capital_loan", 0)

print(f"Verification Result:")
print(f"Working Capital Requirement: {wc_req}")
print(f"Working Capital Finance:    {wc_loan}")
print(f"Match: {'YES' if abs(wc_req - wc_loan) < 1 else 'NO'}")
