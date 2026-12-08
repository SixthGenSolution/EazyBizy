import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from cma.intake_mapper import CMAIntake


def test_unbalanced_means_of_finance_is_logged_as_advisory(caplog):
    payload = {
        "applicant": {
            "name": "Test Applicant",
            "father_spouse_name": "",
            "dob": "",
            "pan": "",
            "aadhaar": "",
            "mobile": "",
            "email": "",
            "address": "",
            "city": "",
            "state": "",
            "pincode": "",
            "education": "",
            "experience_years": 0,
        },
        "business": {
            "entity_name": "Test Business",
            "constitution": "Proprietorship",
            "activity": "Manufacturing",
            "gst_number": "",
            "udyam_registration": "",
            "commencement_date": "",
        },
        "loan": {
            "purpose": "",
            "loan_type": "",
            "scheme": "",
            "amount": 0,
            "preferred_bank": "",
            "tenure_months": 60,
            "moratorium_months": 0,
            "interest_rate": 9.5,
        },
        "project_cost": {"land": 100},
        "means_of_finance": {
            "promoter_contribution": 0,
            "unsecured_loans": 0,
            "subsidy": 0,
            "term_loan": 0,
            "working_capital_loan": 0,
            "other_funding": 0,
        },
        "products": [],
        "manpower": [],
        "opex": {
            "rent": 0,
            "electricity": 0,
            "water": 0,
            "telephone": 0,
            "internet": 0,
            "transport": 0,
            "repair": 0,
            "stationery": 0,
            "marketing": 0,
            "insurance": 0,
            "professional_fees": 0,
            "misc": 0,
        },
        "wc_norms": {
            "rm_holding_days": 60,
            "wip_days": 15,
            "fg_days": 30,
            "receivable_days": 45,
            "creditor_days": 30,
            "cash_holding_days": 15,
        },
        "promoter_net_worth": {},
    }

    intake = CMAIntake.model_validate(payload)

    assert intake.means_of_finance.total_finance == 0
    assert "MoF gap: 100 INR" in caplog.text
