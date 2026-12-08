import os

def patch_file(filepath, old_text, new_text):
    with open(filepath, 'r') as f:
        content = f.read()
    new_content = content.replace(old_text, new_text)
    with open(filepath, 'w') as f:
        f.write(new_content)

# Patch backend/core/engine.py
patch_file(
    'backend/core/engine.py',
    '    wc_loan = R(min(inp.get("working_capital_loan", 0) or max_wc_bank_finance, max_wc_bank_finance or input_working_capital, input_working_capital), 2)',
    '    wc_loan = R(input_working_capital, 2)'
)
