"""
STEP 1 - Quality check of your knowledge base (run it every time you add drugs).
It finds typing mistakes that are easy to miss in Excel, for example:
 * therapeutic low value bigger than the high value
 * toxic threshold lower than the therapeutic maximum
 * fatal threshold lower than the toxic threshold
 * numbers typed as text, duplicate drug names, missing class
Then it runs three test interpretations so you can see the engine working.

How to run:
 python step1_check_knowledge_base.py
"""
import pandas as pd
from tox_engine import _num, interpret_case, load_kb

kb = load_kb()
print(f"Drugs in knowledge base: {len(kb)}")
print("Drugs per class:")
print(kb["drug_class"].replace("", "(missing)").value_counts().to_string())

problems = []
for i, r in kb.iterrows():
    excel_row = r["excel_row"]
    tl, th = _num(r.get("ther_low")), _num(r.get("ther_high"))
    tox, fat = _num(r.get("toxic_from")), _num(r.get("fatal_from"))
    vd = _num(r.get("vd_L_kg"))
    for col in ["ther_low", "ther_high", "toxic_from", "fatal_from", "half_life_h", "vd_L_kg"]:
        val = r.get(col)
        if pd.notna(val) and _num(val) is None:
            problems.append((excel_row, r["drug"], f"'{col}' is not a number: '{val}'"))
    if tl is not None and th is not None and tl > th:
        problems.append((excel_row, r["drug"], "ther_low is bigger than ther_high"))
    if th is not None and tox is not None and tox < th:
        problems.append((excel_row, r["drug"], "toxic_from is lower than ther_high (check the source)"))
    if tox is not None and fat is not None and fat < tox:
        problems.append((excel_row, r["drug"], "fatal_from is lower than toxic_from (possible - check source note)"))
    if tl is None and th is None:
        problems.append((excel_row, r["drug"], "no therapeutic range entered"))
    if not r["drug_class"]:
        problems.append((excel_row, r["drug"], "drug_class is empty"))
    if vd is None:
        problems.append((excel_row, r["drug"], "vd_L_kg is empty (PMR warning will say 'unknown')"))

dups = kb[kb["drug"].str.lower().duplicated(keep=False)]["drug"].unique()
for d in dups:
    problems.append(("-", d, "drug name appears more than once"))

print(f"\nPossible problems found: {len(problems)}")
for row, drug, msg in problems:
    print(f" Excel row {row:<4} {drug:<25} {msg}")

if len(kb) >= 1:
    print("\nTest interpretation using the first drug in your knowledge base:")
    first = kb.iloc[0]
    test_value = _num(first.get("ther_high")) or _num(first.get("ther_low")) or 1.0
    _, _, report = interpret_case([{"name": first["drug"], "value": test_value, "unit": "mg/L"}],
                                  "Femoral (peripheral) blood", kb)
    print(report)

print("\nDONE.")
