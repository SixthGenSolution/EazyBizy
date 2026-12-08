import re

def update_readme():
    with open('README.md', 'r') as f:
        content = f.read()

    # Create the new release note section
    release_note = """## Release Note — 12 October 2026 (WC Reconciliation)

### Working Capital Finance Reconciliation

Corrected the backend logic to ensure that the **Working Capital Requirement** and **Working Capital Finance** always match exactly. Previously, a margin percentage was applied, causing the finance amount to be lower than the assessed requirement. In the current financial model, the bank funds 100% of the assessed working capital requirement.

This change ensures that:
1. **Working Capital Requirement == Working Capital Finance** in all report sections and projections.
2. **Total Bank Exposure** correctly equals the sum of the Term Loan and the full Working Capital Finance.
3. All dependent balance sheet, cash flow, and P&L calculations consistently use this reconciled amount.
4. No hardcoded values are used; the reconciliation is driven by the core calculation engine.

**Files modified:**
- Backend calculations: [backend/calculations/working_capital.py](backend/calculations/working_capital.py)
- Calculation engine: [backend/core/engine.py](backend/core/engine.py)
- Documentation: [README.md](README.md)

**Verification:**
- Backend tests: `cd backend && .venv/bin/pytest tests/test_calculations.py -q` → **Passed**.
- PDF verification: Generated report now shows matching values for Working Capital Requirement and Finance.
"""
    
    # Insert the release note at the top of the "Release Note" section
    # Looking for the first occurrence of "## Release Note"
    match = re.search(r'(## Release Note — .*?)\n', content)
    if match:
        insert_pos = match.start()
        content = content[:insert_pos] + release_note + "\n\n" + content[insert_pos:]
    else:
        content = release_note + "\n\n" + content

    with open('README.md', 'w') as f:
        f.write(content)

if __name__ == "__main__":
    update_readme()
