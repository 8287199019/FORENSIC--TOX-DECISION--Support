"""
STEP 3 - VALIDATION: does the app agree with the experts who wrote published case reports?
Before running: fill case_reports.xlsx (one row per drug per case, see the guide).

How to run:
 python step3_validate_cases.py

What it creates (outputs folder):
 validation_results.xlsx -> every case row with the app's answer next to the expert's answer
 validation_summary.txt -> agreement %, Cohen's kappa, numbers for your Results chapter
 validation_confusion.png -> figure for your thesis
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import ConfusionMatrixDisplay, cohen_kappa_score, confusion_matrix
from tox_engine import interpret_case, load_kb

OUT = "outputs"
os.makedirs(OUT, exist_ok=True)
ORDER = ["Non-toxic", "Toxic", "Potentially fatal"]

kb = load_kb()
cases = pd.read_excel("case_reports.xlsx", sheet_name="cases")
cases = cases[cases["drug_as_reported"].notna() & cases["concentration"].notna()]
cases = cases[~cases["case_id"].astype(str).str.upper().str.startswith("EXAMPLE")].reset_index(drop=True)
print(f"Rows to test: {len(cases)}")

out_rows = []
for _, c in cases.iterrows():
    site = str(c.get("sample_site", "Unknown"))
    res, _, _ = interpret_case([{"name": str(c["drug_as_reported"]), "value": c["concentration"],
                                 "unit": c["unit"]}], site, kb)
    r = res[0]
    out_rows.append({
        **c.to_dict(),
        "app_drug_match": r.get("drug", "NOT FOUND"),
        "app_conc_mg_L": r.get("conc_mg_L"),
        "app_detailed_category": r.get("category", "NOT FOUND"),
        "app_category": r.get("simple_category", "NOT FOUND"),
    })

res = pd.DataFrame(out_rows)
res["expert_category"] = res["expert_category"].astype(str).str.strip()
valid = res[(res["app_category"].isin(ORDER)) & (res["expert_category"].isin(ORDER))].copy()
valid["agree"] = valid["app_category"] == valid["expert_category"]
res = res.merge(valid[["agree"]], left_index=True, right_index=True, how="left")
res.to_excel(os.path.join(OUT, "validation_results.xlsx"), index=False)

not_found = (res["app_category"] == "NOT FOUND").sum()
unclassified = len(res) - len(valid) - not_found
n = len(valid)
lines = [f"Rows in case_reports.xlsx: {len(res)}",
         f"Drug not found in knowledge base: {not_found}",
         f"Could not be classified (missing reference values or expert category): {unclassified}",
         f"Rows used for agreement statistics: {n}"]

if n >= 2:
    agree = valid["agree"].mean() * 100
    k = cohen_kappa_score(valid["expert_category"], valid["app_category"], labels=ORDER)
    kw = cohen_kappa_score(valid["expert_category"], valid["app_category"], labels=ORDER, weights="linear")
    band = ("poor" if k < 0 else "slight" if k <= 0.20 else "fair" if k <= 0.40 else
            "moderate" if k <= 0.60 else "substantial" if k <= 0.80 else "almost perfect")
    lines += [f"Percent agreement: {agree:.1f}%",
              f"Cohen's kappa (unweighted): {k:.3f} -> '{band}' agreement (Landis & Koch 1977)",
              f"Cohen's kappa (linear weighted): {kw:.3f}", "",
              "Agreement by expert category:"]
    for cat in ORDER:
        sub = valid[valid["expert_category"] == cat]
        if len(sub):
            lines.append(f" {cat:<18} n = {len(sub):<3} agreement = {100*sub['agree'].mean():.1f}%")
    cm = confusion_matrix(valid["expert_category"], valid["app_category"], labels=ORDER)
    fig, ax = plt.subplots(figsize=(5.5, 4.8))
    ConfusionMatrixDisplay(cm, display_labels=ORDER).plot(ax=ax, cmap="Blues", colorbar=False)
    ax.set_xlabel("App category")
    ax.set_ylabel("Expert (case report) category")
    ax.set_title("App vs expert interpretation")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "validation_confusion.png"), dpi=200)
    lines += ["", "Disagreements (study these for your Discussion chapter):"]
    for _, r in valid[~valid["agree"]].iterrows():
        lines.append(f" case {r['case_id']}: {r['drug_as_reported']} {r['concentration']} {r['unit']} "
                     f"-> expert: {r['expert_category']}, app: {r['app_category']} ({r['app_detailed_category']})")

text = "\n".join(lines)
print(text)
with open(os.path.join(OUT, "validation_summary.txt"), "w", encoding="utf-8") as f:
    f.write(text)

print("\nDONE. Saved validation_results.xlsx, validation_summary.txt, validation_confusion.png")
