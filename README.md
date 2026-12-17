# Forensic Post-Mortem Toxicology Decision Support System (142 Drugs)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.67+-FF4B4B.svg)](https://streamlit.io)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

An AI-assisted Clinical & Forensic Toxicology Decision-Support System for interpreting post-mortem and clinical drug concentrations across **142 critical forensic compounds** and multiple biological matrices.

Developed as a deterministic, explainable **Symbolic AI (Rule-Based Expert System)** following validated toxicological reference databases (Schulz et al., 2020; Baselt, 2020; DrugBank Online).

---

## Key Features

1. **142 Forensically Critical Drugs:**
   - Opioids, Benzodiazepines, Cardiovascular drugs, Antipsychotics, Antidepressants (TCAs, SSRIs, SNRIs), Antiepileptics, Barbiturates, Stimulants, Antihistamines, Muscle relaxants, Analgesics, and Lethal Poisons (Cyanide, Organophosphates, Paraquat, Carbon Monoxide).
2. **Quantitative Range Classification:**
   - Automatic classification into *Below therapeutic*, *Therapeutic*, *Above therapeutic*, *Toxic*, or *Comatose-fatal (Potentially Lethal)* ranges.
   - Interactive logarithmic range chart displaying measured concentration vs reference zones.
3. **Lethal Thresholds & Pharmacokinetics ($V_d$, $t_{1/2}$):**
   - Displays therapeutic range, toxic threshold, comatose-fatal/lethal threshold, elimination half-life ($t_{1/2}$), and volume of distribution ($V_d$).
4. **Post-Mortem Redistribution (PMR) Risk Assessment:**
   - Evaluates PMR propensity ($V_d \ge 3.0$ L/kg = High Risk) and anatomical sample site risks (e.g. Heart/Central blood vs Femoral blood).
5. **Multi-Matrix Forensic Support:**
   - Evaluates:
     - `Blood (femoral / peripheral - gold standard)`
     - `Blood (heart / central)`
     - `Blood (general / unspecified)`
     - `Urine`
     - `Intestine with contents`
     - `Liver / Gallbladder`
     - `Kidney`
     - `Spleen`
     - `Bile`
     - `Antemortem blood / plasma / serum`
   - Incorporates matrix-specific toxicokinetic alerts (e.g., GI contents represent unabsorbed depot; liver/bile sequesters lipophilic drugs up to 30x blood; urine indicates past clearance).
6. **Synergistic Drug Interaction Alerts:**
   - Detects multi-CNS depressant combinations and flags high-risk Opioid + Benzodiazepine synergistic respiratory depression.
7. **Automated Forensic Draft Report Generator:**
   - Produces structured, ready-to-use forensic paragraphs suitable for autopsy and toxicology case files.

---

## Project Structure

```
Project2_PMTox_AI_Code/
├── app.py                         # Streamlit interactive web application
├── tox_engine.py                  # Core Symbolic AI inference engine & rules
├── update_knowledge_base_142.py   # Script generating the 142-drug database
├── knowledge_base.xlsx            # Database of 142 drugs with reference thresholds & Vd
├── case_reports.xlsx              # 45 published forensic autopsy case reports
├── sus_responses.csv              # Usability study participant responses
├── test_all_scenarios.py          # Automated 7-scenario functional verification suite
├── step1_check_knowledge_base.py  # Knowledge base data integrity validator
├── step3_validate_cases.py        # Case validation & Cohen's kappa agreement calculation
├── step4_sus_score.py             # System Usability Scale (SUS) score analyzer
├── requirements.txt               # Required Python packages
├── outputs/                       # Validation tables, confusion matrix, and summaries
└── README.md                      # Project documentation
```

---

## Quickstart Guide (How to Run)

### 1. Prerequisites
- Python 3.10, 3.11, or 3.12 installed on your computer.

### 2. Clone or Download this Repository
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```
*(Or download and extract the ZIP file).*

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Web Application
```bash
python -m streamlit run app.py
```
Open your browser and navigate to:
```
http://localhost:8501
```

---

## Validation & Test Verification

You can verify the scientific integrity and reproducibility of the system at any time:

1. **Verify Functional Scenarios (100% Pass):**
   ```bash
   python test_all_scenarios.py
   ```
2. **Validate against 45 Published Autopsy Cases (91.1% Agreement, $\kappa = 0.866$):**
   ```bash
   python step3_validate_cases.py
   ```
3. **Verify Knowledge Base (142 Drugs, 0 Errors):**
   ```bash
   python step1_check_knowledge_base.py
   ```
4. **Calculate System Usability Scale (SUS) Score:**
   ```bash
   python step4_sus_score.py
   ```

---

## Literature References & Citations

- **Schulz, M., et al.** (2020). *Therapeutic and toxic blood concentrations of nearly 1,000 drugs and other xenobiotics*. Critical Care, 24(1), 195. [PMC7201985](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7201985/)
- **Baselt, R. C.** (2020). *Disposition of Toxic Drugs and Chemicals in Man* (12th ed.). Biomedical Publications.
- **DrugBank Online** (2024). *Pharmacokinetic parameters and volume of distribution dataset*. [drugbank.com](https://go.drugbank.com/)
- **Flanagan, R. J., et al.** (2007). *Fundamentals of Analytical Toxicology*. John Wiley & Sons.
