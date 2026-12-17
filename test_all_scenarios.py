"""
test_all_scenarios.py
Automated functional verification of the 7 test scenarios described in Phase D3 of the guide.
Generates Table 2 (Functional testing results) for the dissertation.
"""
import pandas as pd
from tox_engine import interpret_case, load_kb

def run_tests():
    kb = load_kb()
    print(f"Loaded knowledge base with {len(kb)} drugs.\n")
    
    scenarios = [
        {
            "id": 1,
            "description": "Drug at therapeutic value",
            "drugs": [{"name": "diazepam", "value": 0.5, "unit": "mg/L"}],
            "site": "Femoral (peripheral) blood",
            "expected_category": "Therapeutic range",
            "expected_notes": "No PMR / tolerance warnings"
        },
        {
            "id": 2,
            "description": "Drug at exact toxic threshold",
            "drugs": [{"name": "diazepam", "value": 1.5, "unit": "mg/L"}],
            "site": "Femoral (peripheral) blood",
            "expected_category": "Toxic range",
            "expected_notes": "Classified as Toxic"
        },
        {
            "id": 3,
            "description": "Unit conversion (ng/mL to mg/L)",
            "drugs": [{"name": "fentanyl", "value": 2.0, "unit": "ng/mL"}],
            "site": "Femoral (peripheral) blood",
            "expected_category": "Therapeutic range",
            "expected_notes": "Converts 2.0 ng/mL -> 0.002 mg/L"
        },
        {
            "id": 4,
            "description": "Fuzzy name matching with misspelling",
            "drugs": [{"name": "amitryptiline", "value": 0.1, "unit": "mg/L"}],
            "site": "Femoral (peripheral) blood",
            "expected_category": "Therapeutic range",
            "expected_notes": "Matches 'amitriptyline' with high similarity"
        },
        {
            "id": 5,
            "description": "High PMR drug (Vd >= 3 L/kg) in heart blood",
            "drugs": [{"name": "amitriptyline", "value": 0.8, "unit": "mg/L"}],
            "site": "Heart (central) blood",
            "expected_category": "Toxic range",
            "expected_notes": "HIGH risk PMR warning triggered"
        },
        {
            "id": 6,
            "description": "Opioid + Benzodiazepine combination",
            "drugs": [
                {"name": "morphine", "value": 0.05, "unit": "mg/L"},
                {"name": "alprazolam", "value": 0.03, "unit": "mg/L"}
            ],
            "site": "Femoral (peripheral) blood",
            "expected_category": "Therapeutic range for each",
            "expected_notes": "Triggers opioid+benzo synergistic warning & CNS depressant warning"
        },
        {
            "id": 7,
            "description": "Drug not in knowledge base",
            "drugs": [{"name": "unknowncompoundxyz", "value": 5.0, "unit": "mg/L"}],
            "site": "Femoral (peripheral) blood",
            "expected_category": "Not found",
            "expected_notes": "'Not found' alert displayed; no erroneous classification"
        }
    ]
    
    results = []
    print("=" * 80)
    print("PHASE D3 FUNCTIONAL TEST SUITE")
    print("=" * 80)
    
    for s in scenarios:
        res, warnings, report = interpret_case(s["drugs"], s["site"], kb)
        actual_cat = []
        for r in res:
            if not r["found"]:
                actual_cat.append("Not found")
            else:
                actual_cat.append(r["category"])
        actual_cat_str = ", ".join(actual_cat)
        
        passed = False
        if s["id"] == 1 and "Therapeutic range" in actual_cat_str:
            passed = True
        elif s["id"] == 2 and "Toxic range" in actual_cat_str:
            passed = True
        elif s["id"] == 3 and res[0]["conc_mg_L"] == 0.002 and "Therapeutic range" in actual_cat_str:
            passed = True
        elif s["id"] == 4 and res[0]["drug"] == "amitriptyline" and res[0]["match_score"] >= 80:
            passed = True
        elif s["id"] == 5 and "HIGH risk" in res[0]["pmr"]:
            passed = True
        elif s["id"] == 6 and any("Opioid + benzodiazepine" in w for w in warnings):
            passed = True
        elif s["id"] == 7 and not res[0]["found"]:
            passed = True
            
        status = "PASS" if passed else "FAIL"
        print(f"Scenario {s['id']}: {s['description']} -> {status}")
        print(f"  Inputs: {s['drugs']} | Site: {s['site']}")
        print(f"  Actual: {actual_cat_str} | Warnings: {len(warnings)}")
        print("-" * 80)
        
        results.append({
            "Scenario ID": f"S{s['id']}",
            "Scenario Description": s["description"],
            "Input Data": str(s["drugs"]),
            "Specimen Site": s["site"],
            "Expected Output": s["expected_category"],
            "Actual Output": actual_cat_str,
            "Status": status
        })
        
    df_res = pd.DataFrame(results)
    df_res.to_csv("outputs/functional_tests_table2.csv", index=False)
    print("Saved Table 2 results to outputs/functional_tests_table2.csv")

if __name__ == "__main__":
    run_tests()
