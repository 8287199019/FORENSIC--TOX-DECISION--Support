"""
tox_engine.py - The "brain" of the app (a rule-based expert system).
You do NOT run this file directly. app.py and the step scripts import it.

An expert system is a classic form of Artificial Intelligence: the knowledge of
experts is written down as data (the knowledge base) plus IF-THEN rules, and the
computer applies those rules the same way every time.

Main functions:
  load_kb()           read knowledge_base.xlsx
  find_drug()         find a drug even if it is misspelt or a brand name is used (fuzzy matching)
  to_mg_per_L()       convert any common unit to mg/L
  classify()          compare a concentration with therapeutic / toxic / fatal ranges
  pmr_note()          warning about post-mortem redistribution and matrix effects
  interpret_case()    run everything for one case (one or more drugs)
"""
import math
import os
import pandas as pd
from rapidfuzz import fuzz, process

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KB_FILE = os.path.join(_BASE_DIR, "knowledge_base.xlsx") if os.path.exists(os.path.join(_BASE_DIR, "knowledge_base.xlsx")) else "knowledge_base.xlsx"
MATCH_CUTOFF = 80  # fuzzy-match score (0-100) needed to accept a name

UNIT_TO_MG_PER_L = {
    "mg/l": 1.0, "ug/ml": 1.0, "µg/ml": 1.0, "mcg/ml": 1.0,
    "ug/l": 0.001, "µg/l": 0.001, "mcg/l": 0.001, "ng/ml": 0.001,
    "mg/dl": 10.0, "mg/100ml": 10.0, "mg%": 10.0,
    "g/l": 1000.0,
}
UNIT_CHOICES = ["mg/L", "µg/mL", "ng/mL", "µg/L", "mg/dL", "g/L"]

# Comprehensive anatomical and fluid sample sites
SITES = [
    "Blood (femoral / peripheral)",
    "Blood (heart / central)",
    "Blood (general / unspecified)",
    "Urine",
    "Intestine with contents",
    "Liver / Gallbladder",
    "Kidney",
    "Spleen",
    "Bile",
    "Antemortem blood / plasma / serum",
    "Femoral (peripheral) blood",
    "Heart (central) blood",
    "Unknown",
]

# Display sites for clean UI dropdowns
DISPLAY_SITES = [
    "Blood (femoral / peripheral)",
    "Blood (heart / central)",
    "Blood (general / unspecified)",
    "Urine",
    "Intestine with contents",
    "Liver / Gallbladder",
    "Kidney",
    "Spleen",
    "Bile",
    "Antemortem blood / plasma / serum",
    "Unknown",
]

SIMPLE = {
    "Below therapeutic range": "Non-toxic",
    "Therapeutic range": "Non-toxic",
    "Above therapeutic range": "Toxic",
    "Toxic range": "Toxic",
    "Comatose-fatal range": "Potentially fatal",
}

def _num(x):
    try:
        v = float(x)
        return None if math.isnan(v) else v
    except (TypeError, ValueError):
        return None

def load_kb(path=KB_FILE):
    kb = pd.read_excel(path, sheet_name="knowledge_base")
    kb["excel_row"] = kb.index + 2  # row number as seen in Excel (row 1 = headings)
    kb = kb[kb["drug"].notna()].copy()
    kb["drug"] = kb["drug"].astype(str).str.strip()
    kb = kb[~kb["drug"].str.upper().str.startswith("EXAMPLE")]
    kb["synonyms"] = kb["synonyms"].fillna("").astype(str)
    kb["drug_class"] = kb["drug_class"].fillna("").astype(str).str.strip()
    kb["cns_depressant"] = kb["cns_depressant"].fillna("No").astype(str).str.strip().str.lower()
    return kb.reset_index(drop=True)

def _name_index(kb):
    """List of (searchable name, row number) including synonyms and brand names."""
    idx = []
    for i, row in kb.iterrows():
        idx.append((row["drug"].lower(), i))
        for s in str(row["synonyms"]).split(";"):
            if s.strip():
                idx.append((s.strip().lower(), i))
    return idx

def find_drug(name, kb):
    """Return (row, score, matched_text) or (None, best_score, best_text)."""
    idx = _name_index(kb)
    choices = [n for n, _ in idx]
    best = process.extractOne(name.strip().lower(), choices, scorer=fuzz.WRatio)
    if best is None:
        return None, 0, ""
    text, score, pos = best
    if score < MATCH_CUTOFF:
        return None, score, text
    return kb.loc[idx[pos][1]], score, text

def to_mg_per_L(value, unit):
    key = str(unit).strip().lower().replace(" ", "").replace("μ", "µ")
    key = key.split("(")[0]
    if key not in UNIT_TO_MG_PER_L:
        raise ValueError(f"Unknown unit '{unit}'. Use one of: {', '.join(UNIT_CHOICES)}")
    return float(value) * UNIT_TO_MG_PER_L[key]

def classify(conc, row):
    """Compare a concentration (mg/L) with the reference ranges of one drug."""
    tl, th = _num(row.get("ther_low")), _num(row.get("ther_high"))
    tox, fat = _num(row.get("toxic_from")), _num(row.get("fatal_from"))
    if fat is not None and conc >= fat:
        return "Comatose-fatal range"
    if tox is not None and conc >= tox:
        return "Toxic range"
    if th is not None and conc > th:
        return "Above therapeutic range"
    if tl is not None and conc >= tl:
        return "Therapeutic range"
    if tl is not None and conc < tl:
        return "Below therapeutic range"
    if th is not None and conc <= th:
        return "Therapeutic range"
    return "Cannot classify (no reference values)"

def get_pmr_tier(vd):
    """Categorize propensity for post-mortem redistribution based on Vd (L/kg)."""
    if vd is None:
        return "Unknown"
    if vd >= 3.0:
        return "HIGH (Vd ≥ 3.0 L/kg)"
    elif vd >= 1.0:
        return "MODERATE (1.0 ≤ Vd < 3.0 L/kg)"
    else:
        return "LOW (Vd < 1.0 L/kg)"

def matrix_warning(site):
    """Return forensic advisory note for non-blood anatomical/fluid matrices."""
    s = str(site).lower()
    if "urine" in s:
        return ("Matrix Advisory (Urine): Published reference ranges (therapeutic, toxic, comatose-fatal) "
                "are derived for whole blood/serum. Drugs and polar metabolites concentrate extensively in urine "
                "during renal clearance (frequently 10x-100x blood levels). A positive urine level confirms exposure "
                "and renal clearance, but cannot be compared directly to blood thresholds or used alone to determine acute toxicity.")
    if "intestine" in s or "stomach" in s or "gi" in s:
        return ("Matrix Advisory (Intestine with contents): Gastrointestinal tract contents represent unabsorbed "
                "drug depot after oral ingestion. High concentrations confirm acute oral ingestion/overdose prior "
                "to systemic absorption, but concentrations cannot be compared directly with blood reference ranges.")
    if "liver" in s or "gallbladder" in s:
        return ("Matrix Advisory (Liver / Gallbladder): Hepatic parenchyma sequesters lipophilic and basic drugs "
                "(liver-to-blood ratios typically 5:1 to 30:1 or higher). Gallbladder/bile concentrates conjugated metabolites. "
                "Direct comparison of tissue levels with blood reference values will severely overestimate circulating blood toxicity.")
    if "kidney" in s:
        return ("Matrix Advisory (Kidney): Renal tissue concentrates drugs undergoing renal excretion and tubular secretion. "
                "Tissue levels generally exceed circulating blood levels and reflect organ burden rather than circulating systemic toxicity.")
    if "spleen" in s:
        return ("Matrix Advisory (Spleen): Spleen tissue contains sequestered erythrocytes and reticuloendothelial elements. "
                "Valuable for confirmation in putrefied cases or carbon monoxide/hemoglobin binding, but tissue concentrations "
                "do not equate directly to peripheral blood thresholds.")
    if "bile" in s:
        return ("Matrix Advisory (Bile): Bile serves as an excretory reservoir for glucuronidated and parent compounds "
                "via enterohepatic circulation (often 10x-100x blood levels). Highly sensitive for qualitative detection, "
                "but blood reference concentrations cannot be directly applied.")
    return None

def pmr_note(row, site):
    """Detailed forensic evaluation of post-mortem redistribution and matrix behavior."""
    s = str(site).lower()
    vd = _num(row.get("vd_L_kg"))

    # Visceral / non-blood matrices
    if any(m in s for m in ["urine", "intestine", "liver", "gallbladder", "kidney", "spleen", "bile"]):
        mat = matrix_warning(site)
        vd_note = f" (Drug Vd = {vd:g} L/kg)." if vd is not None else "."
        return f"{mat}{vd_note}"

    if "antemortem" in s:
        return "Antemortem sample: post-mortem redistribution does not apply."
    if vd is None:
        return "Volume of distribution not in the database: post-mortem redistribution risk unknown."
    if vd >= 3:
        if "heart" in s or "central" in s:
            return (f"HIGH risk of post-mortem redistribution (Vd = {vd:g} L/kg, sample = heart blood). "
                    "The measured value may be falsely high. A femoral blood result is preferred.")
        return (f"Drug has a large volume of distribution (Vd = {vd:g} L/kg), so post-mortem "
                "redistribution is possible even in peripheral blood. Interpret with caution.")
    return f"Lower post-mortem redistribution potential (Vd = {vd:g} L/kg)."

def interpret_case(drugs, site, kb):
    """
    drugs = list of dicts: {"name": ..., "value": ..., "unit": ...}
    Returns a list of result dicts plus a list of case-level warnings and a report text.
    """
    results, warnings = [], []

    # Check for matrix advisory
    mat_warn = matrix_warning(site)
    if mat_warn:
        warnings.append(mat_warn)

    for d in drugs:
        row, score, matched = find_drug(d["name"], kb)
        if row is None:
            results.append({"input_name": d["name"], "found": False, "match_score": score,
                            "suggestion": matched})
            continue
        conc = to_mg_per_L(d["value"], d["unit"])
        cat = classify(conc, row)
        vd = _num(row.get("vd_L_kg"))
        r = {
            "input_name": d["name"],
            "input_value": d["value"],
            "input_unit": d["unit"],
            "found": True,
            "drug": row["drug"],
            "match_score": score,
            "drug_class": row["drug_class"],
            "conc_mg_L": conc,
            "category": cat,
            "simple_category": SIMPLE.get(cat, "Unclassified"),
            "ther_low": _num(row.get("ther_low")),
            "ther_high": _num(row.get("ther_high")),
            "toxic_from": _num(row.get("toxic_from")),
            "fatal_from": _num(row.get("fatal_from")),
            "half_life_h": _num(row.get("half_life_h")),
            "vd_L_kg": vd,
            "pmr_tier": get_pmr_tier(vd),
            "notes": str(row.get("notes", "")).strip() if pd.notna(row.get("notes")) else "",
            "cns": row["cns_depressant"] in ("yes", "y", "1", "true"),
            "pmr": pmr_note(row, site),
        }
        if row["drug_class"].lower() in ("opioid", "opioids"):
            r["extra"] = ("Opioid tolerance: regular users may survive concentrations that are fatal "
                          "to non-users. Case history is essential.")
        results.append(r)

    found = [r for r in results if r["found"]]
    cns = [r["drug"] for r in found if r["cns"]]
    if len(cns) >= 2:
        warnings.append("Two or more CNS depressants detected (" + ", ".join(cns) + "). Their effects on "
                        "breathing and consciousness add up, so the combination can be dangerous even "
                        "when each drug alone is in or near the therapeutic range.")
    classes = {r["drug_class"].lower() for r in found}
    if any("opioid" in c for c in classes) and any("benzodiazepine" in c for c in classes):
        warnings.append("Opioid + benzodiazepine combination: a well-known high-risk combination "
                        "for fatal respiratory depression.")
    return results, warnings, make_report(results, warnings, site)

def _fmt(x):
    return "n/a" if x is None else f"{x:g}"

def make_report(results, warnings, site):
    lines = ["AUTOMATED FORENSIC TOXICOLOGY INTERPRETATION (decision support only)", f"Sample: {site}", ""]
    for r in results:
        if not r["found"]:
            lines.append(f"- '{r['input_name']}': not found in the knowledge base "
                         f"(closest: '{r['suggestion']}'). No interpretation made.")
            continue
        ther_s = f"{_fmt(r['ther_low'])} - {_fmt(r['ther_high'])}" if (r['ther_low'] is not None or r['ther_high'] is not None) else "n/a"
        tox_s = f"from {_fmt(r['toxic_from'])}" if r['toxic_from'] is not None else "n/a"
        fat_s = f"from {_fmt(r['fatal_from'])}" if r['fatal_from'] is not None else "n/a"
        vd_s = f"{_fmt(r.get('vd_L_kg'))} L/kg" if r.get('vd_L_kg') is not None else "n/a"
        hl_s = f"{_fmt(r.get('half_life_h'))} h" if r.get('half_life_h') is not None else "n/a"

        lines.append(
            f"- {r['drug']} ({r['drug_class']}): {r['conc_mg_L']:g} mg/L -> {r['category'].upper()}.\n"
            f"  * Reference values (mg/L): therapeutic {ther_s}, toxic {tox_s}, comatose-fatal (lethal) {fat_s}.\n"
            f"  * Pharmacokinetics & PMR: Vd = {vd_s} (PMR Propensity: {r.get('pmr_tier', 'Unknown')}), t1/2 = {hl_s}.\n"
            f"  * Assessment: {r['pmr']}" + (f"\n  * Tolerance Note: {r['extra']}" if r.get("extra") else "")
        )
    if warnings:
        lines.append("")
        lines.append("Case warnings & alerts:")
        lines.extend("- " + w for w in warnings)
    lines += ["",
              "Limitations: reference ranges are only an orientation. Tolerance, drug interactions, "
              "disease, time between intake and sampling, and post-mortem changes can change the meaning "
              "of a concentration. The final opinion must be given by a qualified forensic toxicologist "
              "or pathologist using the full case history and autopsy findings."]
    return "\n".join(lines)
