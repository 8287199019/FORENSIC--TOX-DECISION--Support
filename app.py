"""
app.py - Forensic Post-mortem Toxicology Interpreter Web Application.

A rule-based Clinical & Forensic Decision Support System for interpreting
post-mortem and clinical drug concentrations across 142 critical forensic compounds.

How to run:
  python -m streamlit run app.py
Opens in your browser at: http://localhost:8501
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import streamlit as st
from tox_engine import DISPLAY_SITES, UNIT_CHOICES, interpret_case, load_kb

st.set_page_config(
    page_title="Forensic PM Tox Interpreter (142 Drugs)",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def get_kb():
    return load_kb()

COLORS = {
    "Below therapeutic range": "#7f8c8d",
    "Therapeutic range": "#27ae60",
    "Above therapeutic range": "#e67e22",
    "Toxic range": "#d35400",
    "Comatose-fatal range": "#c0392b",
    "Cannot classify (no reference values)": "#34495e"
}

def _fmt_val(x):
    if x is None:
        return "N/A"
    return f"{x:g}"

def range_chart(r):
    """Horizontal bar chart showing where the measured value sits on a log scale."""
    vals = [float(v) for v in [r.get("ther_low"), r.get("ther_high"), r.get("toxic_from"), r.get("fatal_from"), r.get("conc_mg_L")]
            if v is not None and float(v) > 0]
    if not vals:
        return None

    lo = max(min(vals) / 5.0, 1e-4)
    hi = max(vals) * 5.0
    if hi <= lo:
        hi = lo * 10.0

    fig, ax = plt.subplots(figsize=(8, 1.8))
    ax.set_xscale("log")
    ax.set_xlim(lo, hi)

    bands = []
    if r.get("ther_low") is not None and r.get("ther_high") is not None:
        bands.append((r["ther_low"], r["ther_high"], "#27ae60", "Therapeutic Range"))
    if r.get("toxic_from") is not None:
        end = r["fatal_from"] if (r.get("fatal_from") is not None and r["fatal_from"] > r["toxic_from"]) else hi
        bands.append((r["toxic_from"], end, "#e67e22", "Toxic Range"))
    if r.get("fatal_from") is not None:
        bands.append((r["fatal_from"], hi, "#c0392b", "Comatose-Fatal / Lethal"))

    for a, b, c, lab in bands:
        ax.axvspan(a, b, color=c, alpha=0.35, label=lab)

    meas = r["conc_mg_L"]
    ax.axvline(meas, color="#111111", linewidth=2.8, linestyle="-", label=f"Measured ({meas:g} mg/L)")

    ax.set_yticks([])
    ax.set_xlabel("Concentration (mg/L, logarithmic scale)", fontsize=9, fontweight="bold")
    ax.grid(True, which="both", linestyle=":", alpha=0.4)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.45), ncol=4, fontsize=8, frameon=True)
    plt.tight_layout()
    return fig

# Title Banner
st.title("🔬 Forensic Post-Mortem Toxicology Decision Support System")
st.markdown(
    "**Automated Expert System for Drug Quantification, Lethal Dose Assessment, and Post-Mortem Redistribution (PMR)**  \n"
    "*Validated on 142 forensically significant drugs across multiple biological matrices.*"
)

try:
    kb = get_kb()
except FileNotFoundError:
    st.error("❌ `knowledge_base.xlsx` not found. Please ensure the knowledge base file is in the project folder.")
    st.stop()

tab_case, tab_kb, tab_matrices, tab_help = st.tabs([
    "🧪 Interpret a Case",
    "📚 Knowledge Base (142 Drugs)",
    "🫀 Specimen Matrices & PMR",
    "ℹ️ How It Works & Architecture"
])

# -----------------------------------------------------------------------------
# TAB 1: INTERPRET A CASE
# -----------------------------------------------------------------------------
with tab_case:
    st.subheader("Case Entry & Toxicological Assessment")
    
    col_s1, col_s2 = st.columns([2, 1])
    with col_s1:
        site = st.selectbox(
            "Sample Type / Anatomical Matrix",
            DISPLAY_SITES,
            help="Select the biological specimen. Note: Published reference thresholds are calibrated against peripheral whole blood."
        )
    with col_s2:
        n = st.number_input("Number of drugs detected", min_value=1, max_value=8, value=1, step=1)

    # Matrix alert on selection
    if site == "Blood (femoral / peripheral)":
        st.success("✅ **Gold Standard Matrix:** Femoral (peripheral) blood is least vulnerable to post-mortem redistribution.")
    elif "heart" in site.lower() or "central" in site.lower():
        st.warning("⚠️ **PMR Warning:** Central / Heart blood is highly susceptible to post-mortem drug diffusion from liver and myocardium.")
    elif site in ["Urine", "Intestine with contents", "Liver / Gallbladder", "Kidney", "Spleen", "Bile"]:
        st.info(f"ℹ️ **Visceral / Fluid Matrix Selected ({site}):** Blood reference ranges provide baseline orientation. Refer to the matrix advisory in the report.")

    st.markdown("#### Drug Detection Inputs")
    drugs = []
    for i in range(int(n)):
        c1, c2, c3 = st.columns([3, 2, 2])
        name = c1.text_input(f"Drug {i+1} Name / Synonym / Brand", key=f"name{i}", placeholder="e.g. morphine, diazepam, fentanyl")
        value = c2.number_input(f"Measured Value {i+1}", min_value=0.0, format="%.4f", key=f"val{i}")
        unit = c3.selectbox(f"Unit {i+1}", UNIT_CHOICES, key=f"unit{i}")
        if name.strip() and value > 0:
            drugs.append({"name": name, "value": value, "unit": unit})

    interpret_clicked = st.button("🚀 Run Toxicology Interpretation", type="primary", use_container_width=True)

    if interpret_clicked:
        if not drugs:
            st.warning("⚠️ Please enter at least one drug name and a concentration above 0.0.")
        else:
            results, warnings, report = interpret_case(drugs, site, kb)
            
            st.markdown("---")
            st.subheader("📋 Toxicological Findings & Evaluation")

            for r in results:
                if not r["found"]:
                    st.error(
                        f"❌ **Drug '{r['input_name']}' was not recognized** in the 142-drug knowledge base. "
                        f"(Closest candidate: *'{r['suggestion']}'*, similarity: {r['match_score']:.0f}%). "
                        "Please verify spelling or search the Knowledge Base tab."
                    )
                    st.markdown("---")
                    continue

                # Header with drug details
                drug_display_name = r['drug'].capitalize()
                head = f"### {drug_display_name} ({r['drug_class']}) — Measured: **{r['conc_mg_L']:g} mg/L**"
                if r.get("input_unit") and r["input_unit"] != "mg/L":
                    head += f" *(Converted from {r['input_value']:g} {r['input_unit']})*"
                if r["match_score"] < 100:
                    head += f"  \n*Matched input '{r['input_name']}' with {r['match_score']:.0f}% confidence.*"
                st.markdown(head)

                # Status Badge
                color = COLORS.get(r["category"], "#555")
                st.markdown(
                    f"<div style='background:{color};color:white;padding:10px 18px;border-radius:8px;"
                    f"display:inline-block;font-weight:700;font-size:17px;margin-bottom:14px;letter-spacing:0.5px'>"
                    f"CLASSIFICATION: {r['category'].upper()}</div>",
                    unsafe_allow_html=True
                )

                # Reference Ranges & Lethal Thresholds
                st.markdown("##### 📊 Reference Ranges & Lethal Dose Thresholds (mg/L)")
                col_m1, col_m2, col_m3, col_m4 = st.columns(4)
                
                col_m1.metric("Measured Concentration", f"{r['conc_mg_L']:g} mg/L")
                
                ther_text = f"{_fmt_val(r['ther_low'])} – {_fmt_val(r['ther_high'])} mg/L" if (r['ther_low'] is not None or r['ther_high'] is not None) else "N/A"
                col_m2.metric("Therapeutic Range", ther_text)
                
                tox_text = f"≥ {_fmt_val(r['toxic_from'])} mg/L" if r['toxic_from'] is not None else "N/A"
                col_m3.metric("Toxic Range (from)", tox_text)
                
                fatal_text = f"≥ {_fmt_val(r['fatal_from'])} mg/L" if r['fatal_from'] is not None else "N/A"
                col_m4.metric("Fatal / Lethal Threshold", fatal_text)

                # Pharmacokinetics & PMR Metrics
                st.markdown("##### 🧬 Pharmacokinetics & Post-Mortem Redistribution (PMR)")
                col_p1, col_p2, col_p3 = st.columns(3)
                
                vd_text = f"{_fmt_val(r['vd_L_kg'])} L/kg" if r['vd_L_kg'] is not None else "N/A"
                col_p1.metric("Volume of Distribution (Vd)", vd_text)
                
                pmr_tier = r.get("pmr_tier", "Unknown")
                col_p2.metric("PMR Propensity Tier", pmr_tier)
                
                hl_text = f"{_fmt_val(r['half_life_h'])} hours" if r['half_life_h'] is not None else "N/A"
                col_p3.metric("Elimination Half-Life (t½)", hl_text)

                # Concentration Chart
                if r["category"] != "Cannot classify (no reference values)":
                    fig = range_chart(r)
                    if fig is not None:
                        st.pyplot(fig)

                # PMR and Specimen Matrix Evaluation Card
                st.info(f"**🔬 Post-Mortem Redistribution (PMR) & Matrix Assessment:**\n\n{r['pmr']}")

                # Tolerance / Clinical Notes
                if r.get("extra"):
                    st.warning(f"⚠️ **Tolerance Caution:** {r['extra']}")
                if r.get("notes"):
                    st.caption(f"📖 **Pharmacological Reference Note:** {r['notes']}")

                st.markdown("---")

            # Case-Level Warnings
            if warnings:
                st.markdown("### ⚠️ Critical Alerts & Case Warnings")
                for w in warnings:
                    st.error(w)

            # Draft Interpretation Text
            st.markdown("### 📝 Draft Expert Interpretation Report")
            st.text_area("Forensic Interpretation Paragraph (ready for case file / autopsy report)", report, height=280)
            st.download_button(
                label="📥 Download Forensic Interpretation Report (.txt)",
                data=report,
                file_name="forensic_toxicology_report.txt",
                mime="text/plain"
            )

# -----------------------------------------------------------------------------
# TAB 2: KNOWLEDGE BASE (142 DRUGS)
# -----------------------------------------------------------------------------
with tab_kb:
    st.subheader(f"Forensic Toxicology Knowledge Base ({len(kb)} Validated Drugs)")
    st.markdown(
        "Compiled from Schulz et al. (2020) *Critical Care*, Baselt (2020) *Disposition of Toxic Drugs and Chemicals in Man*, "
        "and DrugBank Online. Concentrations are calibrated in **mg/L**."
    )

    c_f1, c_f2 = st.columns([2, 1])
    with c_f1:
        q = st.text_input("🔍 Search by drug name or synonym", placeholder="e.g. fentanyl, diazepam, paracetamol")
    with c_f2:
        classes = ["All Classes"] + sorted(list(kb["drug_class"].unique()))
        selected_class = st.selectbox("Filter by Drug Class", classes)

    view = kb.copy()
    if selected_class != "All Classes":
        view = view[view["drug_class"] == selected_class]
    if q.strip():
        view = view[view["drug"].str.contains(q, case=False, na=False) |
                    view["synonyms"].str.contains(q, case=False, na=False)]

    view_display = view.drop(columns=["excel_row"], errors="ignore").copy()
    view_display["drug"] = view_display["drug"].str.capitalize()
    
    # Rename columns for clear presentation
    col_rename = {
        "drug": "Drug Name",
        "synonyms": "Synonyms & Brands",
        "drug_class": "Class",
        "cns_depressant": "CNS Depressant",
        "ther_low": "Therapeutic Low (mg/L)",
        "ther_high": "Therapeutic High (mg/L)",
        "toxic_from": "Toxic Threshold (mg/L)",
        "fatal_from": "Fatal / Lethal Threshold (mg/L)",
        "half_life_h": "Half-life t½ (h)",
        "vd_L_kg": "Vd (L/kg)",
        "notes": "Forensic Notes",
        "source": "Primary Reference Source"
    }
    view_display = view_display.rename(columns=col_rename)

    st.dataframe(view_display, hide_index=True, use_container_width=True)
    st.caption(f"Displaying {len(view_display)} of {len(kb)} drugs in knowledge base.")

# -----------------------------------------------------------------------------
# TAB 3: SPECIMEN MATRICES & PMR
# -----------------------------------------------------------------------------
with tab_matrices:
    st.subheader("Biological Matrices & Toxicokinetic Redistribution in Forensic Toxicology")
    st.markdown("""
### 1. Specimen Matrix Profiles
Published forensic reference concentrations (therapeutic, toxic, comatose-fatal) are established for **Whole Blood / Plasma**.
When analyzing alternate matrices, toxicologists must apply matrix-specific toxicokinetics:

| Matrix | Forensic Utility | Toxicokinetic Significance | Direct Blood Range Comparability |
| :--- | :--- | :--- | :--- |
| **Blood (Femoral / Peripheral)** | **Gold Standard** for post-mortem quantitative toxicology | Minimal redistribution; anatomically isolated from visceral organs | **Directly Applicable** |
| **Blood (Heart / Central)** | Rapid sampling; screening | Highly prone to post-mortem diffusion from myocardium, lungs, and liver (C/P ratio > 1.0) | **Falsely Elevated for High Vd Drugs** |
| **Urine** | Confirmation of exposure & clearance | Renal filtration concentrates drugs/metabolites 10x–100x above blood; reflects past clearance | **No (Qualitative Exposure Marker)** |
| **Intestine with Contents** | Detection of acute oral overdose | Represents unabsorbed gastrointestinal drug depot; confirms recent ingestion | **No (Reflects Unabsorbed Mass)** |
| **Liver / Gallbladder** | High drug sequestration | Primary metabolic organ; basic lipophilic drugs sequester heavily (liver:blood 5:1 to 30:1+) | **No (Substantially Higher than Blood)** |
| **Kidney** | Evaluation of renal clearance & nephrotoxins | Renal parenchyma concentrates filtered/secreted compounds | **No (Reflects Tissue Retention)** |
| **Spleen** | Backup matrix for putrefied cases | Vascular erythrocyte reservoir; excellent for carbon monoxide (COHb) and red-cell bound drugs | **No (Requires Tissue Factor)** |
| **Bile** | Confirmation when blood is unavailable | Biliary excretion concentrates glucuronide conjugates; high sensitivity for opioids/benzodiazepines | **No (Excretory Reservoir)** |

---

### 2. Post-Mortem Redistribution (PMR) Principles
- **Volume of Distribution ($V_d$):**
  - **$V_d \\ge 3.0$ L/kg (High Risk):** Basic, lipophilic compounds (e.g., tricyclic antidepressants, methadone, chloroquine, digoxin) bind heavily to tissue proteins. After somatic death, loss of membrane integrity causes passive diffusion into central blood vessels.
  - **$1.0 \\le V_d < 3.0$ L/kg (Moderate Risk):** Moderate tissue affinity; central blood may show mild elevation.
  - **$V_d < 1.0$ L/kg (Low Risk):** Hydrophilic or highly plasma protein-bound drugs (e.g., paracetamol, ethanol, lithium) remain in intravascular space. Central and peripheral blood levels remain comparable.
- **Central-to-Peripheral (C/P) Ratio:**
  - $C/P > 1.0$ confirms post-mortem redistribution.
  - In cases sampled only from heart blood, measured levels may cross into the "toxic" or "fatal" range without having caused death antemortem.
""")

# -----------------------------------------------------------------------------
# TAB 4: HOW IT WORKS & ARCHITECTURE
# -----------------------------------------------------------------------------
with tab_help:
    st.subheader("System Architecture & Forensic Rules Engine")
    st.markdown("""
### Explainable Symbolic AI (Rule-Based Expert System)
Unlike "black-box" machine learning algorithms (e.g., deep neural networks) whose internal logic cannot be audited in a court of law,
this application utilizes a **deterministic, fully explainable Symbolic AI Expert System** based on published peer-reviewed toxicological literature.

#### 1. Input Processing & Fuzzy Matching
- When a user enters a drug name (including misspellings, typographical errors, or proprietary trade names), the engine executes **token-weighted Levenshtein distance matching (RapidFuzz)** against generic names and indexed synonyms with an 80% threshold.

#### 2. Deterministic Unit Normalization
- Converts user concentrations from $\\text{ng/mL}$, $\\mu\\text{g/L}$, $\\mu\\text{g/mL}$, $\\text{mg/dL}$, or $\\text{g/L}$ into standard forensic **$\\text{mg/L}$**.

#### 3. Threshold Classification Rules
- Evaluates the concentration against three validated boundaries:
  $$\\text{Therapeutic Low} \\le \\text{Conc} \\le \\text{Therapeutic High} \\implies \\text{Therapeutic}$$
  $$\\text{Toxic Threshold} \\le \\text{Conc} < \\text{Fatal Threshold} \\implies \\text{Toxic}$$
  $$\\text{Conc} \\ge \\text{Fatal Threshold} \\implies \\text{Comatose-Fatal (Potentially Lethal)}$$

#### 4. Synergistic Drug-Drug Interaction Rules
- **Multi-CNS Depressants:** Detects co-presence of 2 or more Central Nervous System depressants (sedatives, hypnotics, opioids, antipsychotics) and flags additive respiratory and consciousness depression.
- **Opioid + Benzodiazepine:** Detects synergistic binding at GABA-A and $\\mu$-opioid receptors, generating a priority clinical warning for fatal respiratory depression.

#### 5. Specimen & PMR Advisory Logic
- Flags post-mortem redistribution potential based on $V_d$ and anatomical site.
- Generates matrix-specific toxicokinetic alerts for urine, intestine, liver, kidney, spleen, and bile.

#### 6. Forensic Limitations & Legal Disclaimer
- Reference ranges represent clinical and post-mortem population orientations.
- Individual tolerance (especially chronic opioid or benzodiazepine consumption), post-mortem interval, ambient temperature, underlying disease, and autopsy findings must always guide the final opinion of a qualified forensic pathologist or toxicologist.
""")
