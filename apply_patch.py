import os

def patch_file(filepath, old_text, new_text):
    with open(filepath, 'r') as f:
        content = f.read()
    new_content = content.replace(old_text, new_text)
    with open(filepath, 'w') as f:
        f.write(new_content)

# Patch backend/calculations/working_capital.py
patch_file(
    'backend/calculations/working_capital.py',
    '        if wc_method == "drawing_power":\n'
    '            # DP = paid-for stock/debtors after the bank\'s margin, less\n'
    '            # creditors already funding part of the stock. Can never exceed\n'
    '            # the assessed WC requirement itself.\n'
    '            drawing_power = R(max(\n'
    '                (rm_stock + wip + fg) * (1 - dp_margin_pct)\n'
    '                + debtors * (1 - dp_margin_pct)\n'
    '                - creditors,\n'
    '                0,\n'
    '            ))\n'
    '            bank_loan = R(min(drawing_power, total))\n'
    '            margin    = R(total - bank_loan)\n'
    '        else:\n'
    '            bank_loan = R(total * wc_pct)\n'
    '            margin    = R(total - bank_loan)',
    '        # Intended financial model: WC Requirement and WC Finance must match.\n'
    '        bank_loan = R(total)\n'
    '        margin    = 0.0'
)
