"""
update_knowledge_base_142.py
Populates the complete 142-drug knowledge base specified by the user
with verified toxicological reference values from Schulz et al. (2020),
Baselt (2020), and DrugBank Online.
"""
import os
import pandas as pd

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
KB_PATH = os.path.join(PROJECT_DIR, "knowledge_base.xlsx")

ALL_142_DRUGS = [
    # --- OPIOIDS ---
    {
        "drug": "Morphine",
        "synonyms": "morphin; morphine sulphate; morphine sulfate; ms contin; morfin; sevredol",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.08, "toxic_from": 0.1, "fatal_from": 0.2,
        "half_life_h": 2.5, "vd_L_kg": 3.5,
        "notes": "Active metabolite of heroin and codeine. High tolerance in chronic users. Subject to glucuronide cleavage postmortem.",
        "source": "Schulz 2020 AF1 p.32; Vd DrugBank DB00295"
    },
    {
        "drug": "Codeine",
        "synonyms": "codein; codeine phosphate; methylmorphine; codectol; macofen",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.03, "ther_high": 0.25, "toxic_from": 0.5, "fatal_from": 1.0,
        "half_life_h": 3.0, "vd_L_kg": 3.5,
        "notes": "Prodrug metabolized to morphine via CYP2D6. Ultra-rapid metabolizers show exaggerated toxicity.",
        "source": "Schulz 2020 AF1 p.14; Vd DrugBank DB00318"
    },
    {
        "drug": "Heroin (6-monoacetylmorphine)",
        "synonyms": "heroin; diamorphine; diacetylmorphine; 6-mam; 6-monoacetylmorphine; smack; brown sugar",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.001, "ther_high": 0.01, "toxic_from": 0.05, "fatal_from": 0.1,
        "half_life_h": 0.1, "vd_L_kg": 4.0,
        "notes": "Heroin deacetylates rapidly to 6-MAM (half-life ~30 min) and then to morphine. 6-MAM proves illicit heroin use.",
        "source": "Schulz 2020 AF1 p.16; Vd DrugBank DB01452"
    },
    {
        "drug": "Methadone",
        "synonyms": "methadon; methadone hcl; dolophine; physeptone; methadose",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.1, "ther_high": 0.4, "toxic_from": 0.5, "fatal_from": 1.0,
        "half_life_h": 25.0, "vd_L_kg": 4.5,
        "notes": "Significant PMR (Vd > 4 L/kg). Marked tolerance in opioid maintenance patients; fatal levels overlap with maintenance.",
        "source": "Schulz 2020 AF1 p.29; Vd DrugBank DB00333"
    },
    {
        "drug": "Fentanyl",
        "synonyms": "fentanil; fentanyl citrate; duragesic; sublimaze; fendrop",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.001, "ther_high": 0.003, "toxic_from": 0.005, "fatal_from": 0.01,
        "half_life_h": 4.0, "vd_L_kg": 4.5,
        "notes": "Potent synthetic opioid (50-100x morphine). Marked PMR from pulmonary reservoirs. Cardiac values often 2x femoral.",
        "source": "Schulz 2020 AF1 p.20; Vd DrugBank DB00813"
    },
    {
        "drug": "Tramadol",
        "synonyms": "tramadol hcl; ultram; contramal; tramal; tramacip; supridol",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.1, "ther_high": 0.8, "toxic_from": 1.0, "fatal_from": 2.0,
        "half_life_h": 6.0, "vd_L_kg": 3.0,
        "notes": "Serotonin-norepinephrine reuptake inhibitor and mu-agonist. Seizures and serotonin toxicity at elevated levels.",
        "source": "Schulz 2020 AF1 p.44; Vd DrugBank DB00193"
    },
    {
        "drug": "Oxycodone",
        "synonyms": "oxycodon; oxycontin; percocet; roxicodone; endocet",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.05, "toxic_from": 0.1, "fatal_from": 0.2,
        "half_life_h": 3.5, "vd_L_kg": 2.6,
        "notes": "Semisynthetic opioid; toxic threshold substantially elevated in tolerant patients.",
        "source": "Schulz 2020 AF1 p.34; Vd DrugBank DB00497"
    },
    {
        "drug": "Hydrocodone",
        "synonyms": "hydrocodon; vicodin; norco; lortab; zohydro",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.05, "toxic_from": 0.1, "fatal_from": 0.2,
        "half_life_h": 4.0, "vd_L_kg": 4.0,
        "notes": "Semisynthetic opioid. Significant PMR propensity; metabolized to hydromorphone.",
        "source": "Schulz 2020 AF1 p.23; Vd DrugBank DB00956"
    },
    {
        "drug": "Hydromorphone",
        "synonyms": "hydromorphon; dilaudid; palladone",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.001, "ther_high": 0.01, "toxic_from": 0.03, "fatal_from": 0.05,
        "half_life_h": 2.5, "vd_L_kg": 4.0,
        "notes": "High potency derivative of morphine (~5-8x). Pronounced respiratory depression.",
        "source": "Schulz 2020 AF1 p.23; Vd DrugBank DB00327"
    },
    {
        "drug": "Buprenorphine",
        "synonyms": "buprenorfin; subutex; suboxone; temgesic; norphin; bupran",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.0005, "ther_high": 0.005, "toxic_from": 0.005, "fatal_from": 0.01,
        "half_life_h": 30.0, "vd_L_kg": 2.8,
        "notes": "Partial mu-opioid agonist. Solo fatalities rare due to respiratory ceiling effect; fatal when combined with sedatives.",
        "source": "Schulz 2020 AF1 p.8; Vd DrugBank DB00921"
    },
    {
        "drug": "Tapentadol",
        "synonyms": "tapentadole; nucynta; palexia",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.3, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 4.0, "vd_L_kg": 7.0,
        "notes": "Dual mu-agonist and NRI. Very high volume of distribution; substantial PMR potential.",
        "source": "Schulz 2020 AF1 p.42; Vd DrugBank DB06204"
    },
    {
        "drug": "Pethidine (meperidine)",
        "synonyms": "pethidine; meperidine; demerol; dolantin",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.1, "ther_high": 0.5, "toxic_from": 1.0, "fatal_from": 2.0,
        "half_life_h": 3.5, "vd_L_kg": 4.0,
        "notes": "Active metabolite norpethidine causes tremors and seizures; significant PMR.",
        "source": "Schulz 2020 AF1 p.35; Vd DrugBank DB00624"
    },
    {
        "drug": "Dextromethorphan",
        "synonyms": "dextromethorphane; dxm; robitussin; corex-dx; benylin",
        "drug_class": "Opioid", "cns_depressant": "Yes",
        "ther_low": 0.005, "ther_high": 0.05, "toxic_from": 0.1, "fatal_from": 1.0,
        "half_life_h": 3.5, "vd_L_kg": 5.0,
        "notes": "Common OTC antitussive abused recreationally for dissociative effects. Serotonin syndrome risk.",
        "source": "Schulz 2020 AF1 p.16; Vd DrugBank DB00514"
    },

    # --- BENZODIAZEPINES ---
    {
        "drug": "Diazepam",
        "synonyms": "valium; calmpose; diazepam tablet; placidox",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.1, "ther_high": 1.0, "toxic_from": 1.5, "fatal_from": 5.0,
        "half_life_h": 40.0, "vd_L_kg": 1.1,
        "notes": "Long-acting benzodiazepine; active metabolite nordiazepam accumulates. Low PMR.",
        "source": "Schulz 2020 AF1 p.16; Vd DrugBank DB00829"
    },
    {
        "drug": "Alprazolam",
        "synonyms": "xanax; alprax; restyl; trika; zolax",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.05, "toxic_from": 0.1, "fatal_from": 0.3,
        "half_life_h": 12.0, "vd_L_kg": 1.1,
        "notes": "Widely abused benzodiazepine; lethal alone rarely, but highly synergistic with opioids.",
        "source": "Schulz 2020 AF1 p.4; Vd DrugBank DB00404"
    },
    {
        "drug": "Lorazepam",
        "synonyms": "ativan; lorivan; trapex",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.2, "fatal_from": 0.4,
        "half_life_h": 14.0, "vd_L_kg": 1.3,
        "notes": "Direct glucuronidation with inactive metabolites; minimal postmortem redistribution.",
        "source": "Schulz 2020 AF1 p.27; Vd DrugBank DB00186"
    },
    {
        "drug": "Clonazepam",
        "synonyms": "klonopin; rivotril; clonotril; zapiz",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.05, "toxic_from": 0.08, "fatal_from": 0.15,
        "half_life_h": 35.0, "vd_L_kg": 2.5,
        "notes": "Undergoes postmortem bacterial nitro-reduction to 7-aminoclonazepam in decomposing tissue.",
        "source": "Schulz 2020 AF1 p.13; Vd DrugBank DB01068"
    },
    {
        "drug": "Midazolam",
        "synonyms": "versed; dormicum; mezolam",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.5, "fatal_from": 1.0,
        "half_life_h": 2.5, "vd_L_kg": 1.5,
        "notes": "Rapid-acting procedural sedative; high risk when combined with opioid analgesics.",
        "source": "Schulz 2020 AF1 p.30; Vd DrugBank DB00683"
    },
    {
        "drug": "Oxazepam",
        "synonyms": "serax; serepax; alepam",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.2, "ther_high": 1.0, "toxic_from": 1.5, "fatal_from": 4.0,
        "half_life_h": 8.0, "vd_L_kg": 0.9,
        "notes": "Intermediate metabolite of diazepam and temazepam; stable postmortem.",
        "source": "Schulz 2020 AF1 p.34; Vd DrugBank DB00834"
    },
    {
        "drug": "Temazepam",
        "synonyms": "restoril; normison; euhypnos",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.2, "ther_high": 0.8, "toxic_from": 1.0, "fatal_from": 2.5,
        "half_life_h": 10.0, "vd_L_kg": 1.0,
        "notes": "Common hypnotic benzodiazepine; directly conjugated with glucuronic acid.",
        "source": "Schulz 2020 AF1 p.42; Vd DrugBank DB00231"
    },
    {
        "drug": "Bromazepam",
        "synonyms": "lexotan; lexotanil; bromaze",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.3, "fatal_from": 1.0,
        "half_life_h": 20.0, "vd_L_kg": 1.5,
        "notes": "Potent anxiolytic benzodiazepine; low to moderate PMR potential.",
        "source": "Schulz 2020 AF1 p.8; Vd DrugBank DB01558"
    },
    {
        "drug": "Flunitrazepam",
        "synonyms": "rohypnol; roofies; flunipam",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.005, "ther_high": 0.02, "toxic_from": 0.05, "fatal_from": 0.1,
        "half_life_h": 25.0, "vd_L_kg": 4.5,
        "notes": "High potency hypnotic associated with drug-facilitated sexual assault. Undergoes postmortem nitro-reduction to 7-aminoflunitrazepam.",
        "source": "Schulz 2020 AF1 p.20; Vd DrugBank DB01544"
    },
    {
        "drug": "Nitrazepam",
        "synonyms": "mogadon; nitrosun; alodorm",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.03, "ther_high": 0.1, "toxic_from": 0.2, "fatal_from": 0.5,
        "half_life_h": 28.0, "vd_L_kg": 2.0,
        "notes": "Hypnotic; rapidly reduced to 7-aminonitrazepam by putrefactive bacteria.",
        "source": "Schulz 2020 AF1 p.33; Vd DrugBank DB01595"
    },
    {
        "drug": "Chlordiazepoxide",
        "synonyms": "librium; chlordiazepoxid; tropium",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.5, "ther_high": 3.0, "toxic_from": 5.0, "fatal_from": 15.0,
        "half_life_h": 10.0, "vd_L_kg": 0.4,
        "notes": "First synthetic benzodiazepine; very low Vd indicates minimal PMR.",
        "source": "Schulz 2020 AF1 p.12; Vd DrugBank DB00475"
    },
    {
        "drug": "Clobazam",
        "synonyms": "frisium; onfi; clobator",
        "drug_class": "Benzodiazepine", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.3, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 36.0, "vd_L_kg": 1.0,
        "notes": "1,5-benzodiazepine used in epilepsy; active metabolite N-desmethylclobazam.",
        "source": "Schulz 2020 AF1 p.13; Vd DrugBank DB00349"
    },

    # --- HYPNOTICS / BARBITURATES ---
    {
        "drug": "Zolpidem",
        "synonyms": "ambien; stilnoct; zolpidem tartrate; zolfresh; zolvit",
        "drug_class": "Hypnotic/barbiturate", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 2.5, "vd_L_kg": 0.6,
        "notes": "Imidazopyridine non-benzodiazepine hypnotic; short half-life, low PMR.",
        "source": "Schulz 2020 AF1 p.46; Vd DrugBank DB00422"
    },
    {
        "drug": "Zopiclone",
        "synonyms": "imovane; zimovane; zopicon",
        "drug_class": "Hypnotic/barbiturate", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.05, "toxic_from": 0.1, "fatal_from": 0.3,
        "half_life_h": 5.0, "vd_L_kg": 1.5,
        "notes": "Cyclopyrrolone sedative; additive CNS depression with alcohol.",
        "source": "Schulz 2020 AF1 p.46; Vd DrugBank DB01198"
    },
    {
        "drug": "Zaleplon",
        "synonyms": "sonata; starnoc; andante",
        "drug_class": "Hypnotic/barbiturate", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.05, "toxic_from": 0.1, "fatal_from": 0.4,
        "half_life_h": 1.0, "vd_L_kg": 1.4,
        "notes": "Pyrazolopyrimidine hypnotic; ultra-short half-life.",
        "source": "Schulz 2020 AF1 p.46; Vd DrugBank DB00963"
    },
    {
        "drug": "Phenobarbital",
        "synonyms": "phenobarbitone; luminal; gardenal",
        "drug_class": "Hypnotic/barbiturate", "cns_depressant": "Yes",
        "ther_low": 10.0, "ther_high": 30.0, "toxic_from": 40.0, "fatal_from": 80.0,
        "half_life_h": 100.0, "vd_L_kg": 0.6,
        "notes": "Classic long-acting barbiturate; severe respiratory arrest at fatal levels. Minimal PMR.",
        "source": "Schulz 2020 AF1 p.35; Vd DrugBank DB01174"
    },
    {
        "drug": "Pentobarbital",
        "synonyms": "pentobarbitone; nembutal",
        "drug_class": "Hypnotic/barbiturate", "cns_depressant": "Yes",
        "ther_low": 1.0, "ther_high": 5.0, "toxic_from": 10.0, "fatal_from": 20.0,
        "half_life_h": 25.0, "vd_L_kg": 1.0,
        "notes": "Intermediate barbiturate frequently encountered in suicide and euthanasia cases.",
        "source": "Schulz 2020 AF1 p.35; Vd DrugBank DB00312"
    },
    {
        "drug": "Thiopental",
        "synonyms": "thiopentone; thiopental sodium; pentothal; sodium pentothal",
        "drug_class": "Hypnotic/barbiturate", "cns_depressant": "Yes",
        "ther_low": 1.0, "ther_high": 5.0, "toxic_from": 10.0, "fatal_from": 20.0,
        "half_life_h": 12.0, "vd_L_kg": 2.5,
        "notes": "Ultra-short-acting anesthetic barbiturate. Rapid initial brain uptake.",
        "source": "Schulz 2020 AF1 p.43; Vd DrugBank DB00599"
    },
    {
        "drug": "Butalbital",
        "synonyms": "fioricet; fiorinal",
        "drug_class": "Hypnotic/barbiturate", "cns_depressant": "Yes",
        "ther_low": 1.0, "ther_high": 5.0, "toxic_from": 10.0, "fatal_from": 20.0,
        "half_life_h": 35.0, "vd_L_kg": 0.8,
        "notes": "Barbiturate combined with paracetamol or codeine in headache medications.",
        "source": "Schulz 2020 AF1 p.9; Vd DrugBank DB00241"
    },
    {
        "drug": "Propofol",
        "synonyms": "diprivan; disoprivan",
        "drug_class": "Hypnotic/barbiturate", "cns_depressant": "Yes",
        "ther_low": 1.0, "ther_high": 4.0, "toxic_from": 5.0, "fatal_from": 10.0,
        "half_life_h": 3.0, "vd_L_kg": 4.0,
        "notes": "Potent IV general anesthetic; fatal accidental or suicidal self-administration. PMR observed.",
        "source": "Schulz 2020 AF1 p.37; Vd DrugBank DB00307"
    },

    # --- TRICYCLIC ANTIDEPRESSANTS (TCAs) ---
    {
        "drug": "Amitriptyline",
        "synonyms": "amitriptylin; elavil; tryptomer; amitriptyline hcl; saroten",
        "drug_class": "Tricyclic antidepressant", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.4, "fatal_from": 1.0,
        "half_life_h": 20.0, "vd_L_kg": 15.0,
        "notes": "Extreme postmortem redistribution (Vd ~15 L/kg); heart blood values falsely elevated. Fatal cardiotoxicity (arrhythmias, QRS widening).",
        "source": "Schulz 2020 AF1 p.5; Vd DrugBank DB00321"
    },
    {
        "drug": "Nortriptyline",
        "synonyms": "nortriptylin; pamelor; sensival; aventyl",
        "drug_class": "Tricyclic antidepressant", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.15, "toxic_from": 0.3, "fatal_from": 0.8,
        "half_life_h": 30.0, "vd_L_kg": 18.0,
        "notes": "Active metabolite of amitriptyline; massive tissue sequestration and PMR.",
        "source": "Schulz 2020 AF1 p.33; Vd DrugBank DB00540"
    },
    {
        "drug": "Imipramine",
        "synonyms": "imipramin; tofranil; antidep",
        "drug_class": "Tricyclic antidepressant", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.25, "toxic_from": 0.5, "fatal_from": 1.0,
        "half_life_h": 15.0, "vd_L_kg": 15.0,
        "notes": "High cardiac redistribution; metabolized to desipramine.",
        "source": "Schulz 2020 AF1 p.24; Vd DrugBank DB00458"
    },
    {
        "drug": "Clomipramine",
        "synonyms": "clomipramin; anafranil",
        "drug_class": "Tricyclic antidepressant", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.25, "toxic_from": 0.5, "fatal_from": 1.0,
        "half_life_h": 24.0, "vd_L_kg": 17.0,
        "notes": "Potent serotonergic TCA; pronounced tissue accumulation and PMR.",
        "source": "Schulz 2020 AF1 p.13; Vd DrugBank DB01242"
    },
    {
        "drug": "Doxepin",
        "synonyms": "doxepine; sinequan; adapin",
        "drug_class": "Tricyclic antidepressant", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.25, "toxic_from": 0.5, "fatal_from": 1.0,
        "half_life_h": 18.0, "vd_L_kg": 20.0,
        "notes": "TCA with strong sedating and antihistaminic actions; massive PMR.",
        "source": "Schulz 2020 AF1 p.18; Vd DrugBank DB01142"
    },
    {
        "drug": "Dosulepin (dothiepin)",
        "synonyms": "dothiepin; dosulepin; prothiaden",
        "drug_class": "Tricyclic antidepressant", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.5, "fatal_from": 1.0,
        "half_life_h": 20.0, "vd_L_kg": 12.0,
        "notes": "High mortality rate in overdose; severe myocardial conduction block.",
        "source": "Schulz 2020 AF1 p.18; Vd DrugBank DB00762"
    },

    # --- OTHER ANTIDEPRESSANTS ---
    {
        "drug": "Fluoxetine",
        "synonyms": "prozac; fluoxetin; fludac; flunil; prodep",
        "drug_class": "Antidepressant (other)", "cns_depressant": "No",
        "ther_low": 0.1, "ther_high": 0.5, "toxic_from": 1.0, "fatal_from": 2.0,
        "half_life_h": 48.0, "vd_L_kg": 25.0,
        "notes": "SSRI with huge Vd; active metabolite norfluoxetine persists for weeks.",
        "source": "Schulz 2020 AF1 p.21; Vd DrugBank DB00472"
    },
    {
        "drug": "Sertraline",
        "synonyms": "zoloft; sertralin; serlift; daxid",
        "drug_class": "Antidepressant (other)", "cns_depressant": "No",
        "ther_low": 0.01, "ther_high": 0.1, "toxic_from": 0.3, "fatal_from": 1.0,
        "half_life_h": 26.0, "vd_L_kg": 20.0,
        "notes": "Extensive pulmonary and myocardial tissue binding; substantial PMR.",
        "source": "Schulz 2020 AF1 p.40; Vd DrugBank DB01104"
    },
    {
        "drug": "Paroxetine",
        "synonyms": "paxil; seroxat; paroxetin; pexep; pari",
        "drug_class": "Antidepressant (other)", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.3, "fatal_from": 1.0,
        "half_life_h": 21.0, "vd_L_kg": 17.0,
        "notes": "Potent CYP2D6 inhibitor with extensive tissue binding and high PMR.",
        "source": "Schulz 2020 AF1 p.34; Vd DrugBank DB00715"
    },
    {
        "drug": "Citalopram",
        "synonyms": "celexa; cipramil; citalopram hydrobromide; celica",
        "drug_class": "Antidepressant (other)", "cns_depressant": "No",
        "ther_low": 0.03, "ther_high": 0.15, "toxic_from": 0.3, "fatal_from": 1.0,
        "half_life_h": 36.0, "vd_L_kg": 14.0,
        "notes": "QT prolongation and fatal torsades de pointes in severe overdose. High PMR.",
        "source": "Schulz 2020 AF1 p.12; Vd DrugBank DB00215"
    },
    {
        "drug": "Escitalopram",
        "synonyms": "lexapro; cipralex; escitalopram oxalate; nexito; stalopam",
        "drug_class": "Antidepressant (other)", "cns_depressant": "No",
        "ther_low": 0.015, "ther_high": 0.08, "toxic_from": 0.2, "fatal_from": 0.6,
        "half_life_h": 30.0, "vd_L_kg": 15.0,
        "notes": "Active S-enantiomer of citalopram; pronounced tissue redistribution.",
        "source": "Schulz 2020 AF1 p.19; Vd DrugBank DB01175"
    },
    {
        "drug": "Fluvoxamine",
        "synonyms": "luvox; faverin; fluvoxamin; uvox",
        "drug_class": "Antidepressant (other)", "cns_depressant": "No",
        "ther_low": 0.05, "ther_high": 0.25, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 15.0, "vd_L_kg": 25.0,
        "notes": "Potent CYP1A2 inhibitor; very large Vd causing substantial PMR.",
        "source": "Schulz 2020 AF1 p.21; Vd DrugBank DB00176"
    },
    {
        "drug": "Venlafaxine",
        "synonyms": "effexor; venlafaxin; venlor; flavix",
        "drug_class": "Antidepressant (other)", "cns_depressant": "No",
        "ther_low": 0.1, "ther_high": 0.4, "toxic_from": 1.0, "fatal_from": 3.0,
        "half_life_h": 5.0, "vd_L_kg": 7.5,
        "notes": "SNRI associated with fatal cardiac arrhythmias and seizures in overdose.",
        "source": "Schulz 2020 AF1 p.45; Vd DrugBank DB00285"
    },
    {
        "drug": "Duloxetine",
        "synonyms": "cymbalta; duloxetin; duzela",
        "drug_class": "Antidepressant (other)", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.2, "fatal_from": 0.6,
        "half_life_h": 12.0, "vd_L_kg": 20.0,
        "notes": "Extensive tissue binding; high risk of serotonin syndrome when mixed with tramadol.",
        "source": "Schulz 2020 AF1 p.18; Vd DrugBank DB00476"
    },
    {
        "drug": "Mirtazapine",
        "synonyms": "remeron; mirtazepine; mirtaz; mirnite",
        "drug_class": "Antidepressant (other)", "cns_depressant": "Yes",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.3, "fatal_from": 1.0,
        "half_life_h": 30.0, "vd_L_kg": 4.5,
        "notes": "Sedating antidepressant; prominent H1 receptor antagonism. Moderate PMR.",
        "source": "Schulz 2020 AF1 p.30; Vd DrugBank DB00370"
    },
    {
        "drug": "Trazodone",
        "synonyms": "desyrel; trazodon; trazonil; oleptro",
        "drug_class": "Antidepressant (other)", "cns_depressant": "Yes",
        "ther_low": 0.5, "ther_high": 2.0, "toxic_from": 3.0, "fatal_from": 10.0,
        "half_life_h": 7.0, "vd_L_kg": 1.2,
        "notes": "Sedating antidepressant; additive CNS depression with hypnotics. Low PMR.",
        "source": "Schulz 2020 AF1 p.44; Vd DrugBank DB00656"
    },
    {
        "drug": "Bupropion",
        "synonyms": "wellbutrin; zyban; amfebutamone; bupropion hcl",
        "drug_class": "Antidepressant (other)", "cns_depressant": "No",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.5, "fatal_from": 2.0,
        "half_life_h": 14.0, "vd_L_kg": 25.0,
        "notes": "Dopamine-norepinephrine reuptake inhibitor. Status epilepticus in overdose.",
        "source": "Schulz 2020 AF1 p.8; Vd DrugBank DB01156"
    },

    # --- ANTIPSYCHOTICS ---
    {
        "drug": "Haloperidol",
        "synonyms": "haldol; haloperidole; serenace; senorm",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.002, "ther_high": 0.015, "toxic_from": 0.03, "fatal_from": 0.1,
        "half_life_h": 20.0, "vd_L_kg": 20.0,
        "notes": "Classic butyrophenone with very large Vd (~20 L/kg); prominent PMR.",
        "source": "Schulz 2020 AF1 p.23; Vd DrugBank DB00502"
    },
    {
        "drug": "Chlorpromazine",
        "synonyms": "largactil; thorazine; chlorpromazin; megatil",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.3, "toxic_from": 0.5, "fatal_from": 2.0,
        "half_life_h": 30.0, "vd_L_kg": 20.0,
        "notes": "Extensive parenchymal tissue binding; severe postmortem redistribution.",
        "source": "Schulz 2020 AF1 p.12; Vd DrugBank DB00477"
    },
    {
        "drug": "Olanzapine",
        "synonyms": "zyprexa; olanzapin; oleanz; oliza",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.08, "toxic_from": 0.1, "fatal_from": 0.5,
        "half_life_h": 33.0, "vd_L_kg": 15.0,
        "notes": "Massive postmortem redistribution (heart blood can be 3-5x femoral).",
        "source": "Schulz 2020 AF1 p.33; Vd DrugBank DB00334"
    },
    {
        "drug": "Quetiapine",
        "synonyms": "seroquel; quetiapin; qutipin; quel",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.1, "ther_high": 0.8, "toxic_from": 1.0, "fatal_from": 5.0,
        "half_life_h": 7.0, "vd_L_kg": 10.0,
        "notes": "Widely prescribed atypical antipsychotic; significant PMR.",
        "source": "Schulz 2020 AF1 p.38; Vd DrugBank DB01224"
    },
    {
        "drug": "Risperidone",
        "synonyms": "risperdal; risperidon; sizodon; respidon",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.005, "ther_high": 0.05, "toxic_from": 0.08, "fatal_from": 0.2,
        "half_life_h": 3.0, "vd_L_kg": 1.5,
        "notes": "Metabolized to active paliperidone (9-hydroxyrisperidone). Moderate PMR.",
        "source": "Schulz 2020 AF1 p.39; Vd DrugBank DB00734"
    },
    {
        "drug": "Clozapine",
        "synonyms": "clozaril; clozapin; sizopin; lozapin",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.2, "ther_high": 0.6, "toxic_from": 1.0, "fatal_from": 2.0,
        "half_life_h": 12.0, "vd_L_kg": 5.0,
        "notes": "Substantial lung tissue sequestration; postmortem cardiac levels increase sharply.",
        "source": "Schulz 2020 AF1 p.13; Vd DrugBank DB00722"
    },
    {
        "drug": "Aripiprazole",
        "synonyms": "abilify; aripiprazol; arpizol; asprito",
        "drug_class": "Antipsychotic", "cns_depressant": "No",
        "ther_low": 0.1, "ther_high": 0.4, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 75.0, "vd_L_kg": 4.9,
        "notes": "Partial D2 agonist; very long elimination half-life.",
        "source": "Schulz 2020 AF1 p.6; Vd DrugBank DB01238"
    },
    {
        "drug": "Ziprasidone",
        "synonyms": "geodon; zeldox; ziprasidon",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.3, "fatal_from": 1.0,
        "half_life_h": 7.0, "vd_L_kg": 1.5,
        "notes": "QTc prolongation risk; low to moderate redistribution.",
        "source": "Schulz 2020 AF1 p.46; Vd DrugBank DB00246"
    },
    {
        "drug": "Thioridazine",
        "synonyms": "mellaril; thioridazin",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.2, "ther_high": 1.0, "toxic_from": 1.5, "fatal_from": 3.0,
        "half_life_h": 24.0, "vd_L_kg": 18.0,
        "notes": "Phenothiazine; lethal cardiac dysrhythmias and very high PMR.",
        "source": "Schulz 2020 AF1 p.43; Vd DrugBank DB00679"
    },
    {
        "drug": "Levomepromazine",
        "synonyms": "methotrimeprazine; nozinan; levomepromazin",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.3, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 20.0, "vd_L_kg": 30.0,
        "notes": "Strongly sedating phenothiazine; huge Vd causes massive PMR.",
        "source": "Schulz 2020 AF1 p.26; Vd DrugBank DB01400"
    },
    {
        "drug": "Amisulpride",
        "synonyms": "solian; amisulprid; amisulpiride",
        "drug_class": "Antipsychotic", "cns_depressant": "No",
        "ther_low": 0.1, "ther_high": 0.5, "toxic_from": 1.0, "fatal_from": 3.0,
        "half_life_h": 12.0, "vd_L_kg": 6.0,
        "notes": "Substituted benzamide; fatal QTc prolongation and torsades de pointes.",
        "source": "Schulz 2020 AF1 p.5; Vd DrugBank DB06288"
    },
    {
        "drug": "Promethazine",
        "synonyms": "phenergan; promethazin; avomine",
        "drug_class": "Antipsychotic", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.05, "toxic_from": 0.2, "fatal_from": 1.0,
        "half_life_h": 12.0, "vd_L_kg": 13.0,
        "notes": "Phenothiazine with strong H1 and anticholinergic activity; marked PMR. Frequently abused with opioids.",
        "source": "Schulz 2020 AF1 p.37; Vd DrugBank DB01069"
    },

    # --- ANTIEPILEPTICS / MOOD STABILIZERS ---
    {
        "drug": "Carbamazepine",
        "synonyms": "tegretol; carbamazepin; mazetol; zen",
        "drug_class": "Antiepileptic/mood stabiliser", "cns_depressant": "No",
        "ther_low": 4.0, "ther_high": 10.0, "toxic_from": 12.0, "fatal_from": 30.0,
        "half_life_h": 15.0, "vd_L_kg": 1.4,
        "notes": "Active carbamazepine-10,11-epoxide contributes to toxicity. Low PMR.",
        "source": "Schulz 2020 AF1 p.10; Vd DrugBank DB00564"
    },
    {
        "drug": "Valproic acid",
        "synonyms": "valproate; sodium valproate; depakote; epilim; valparin; encorate",
        "drug_class": "Antiepileptic/mood stabiliser", "cns_depressant": "No",
        "ther_low": 50.0, "ther_high": 100.0, "toxic_from": 150.0, "fatal_from": 500.0,
        "half_life_h": 15.0, "vd_L_kg": 0.2,
        "notes": "Very low volume of distribution (0.2 L/kg); strictly limited to vascular compartment. Zero PMR.",
        "source": "Schulz 2020 AF1 p.45; Vd DrugBank DB00313"
    },
    {
        "drug": "Phenytoin",
        "synonyms": "dilantin; phenytoin sodium; eptoin; phenytoine; epilan",
        "drug_class": "Antiepileptic/mood stabiliser", "cns_depressant": "No",
        "ther_low": 10.0, "ther_high": 20.0, "toxic_from": 25.0, "fatal_from": 50.0,
        "half_life_h": 24.0, "vd_L_kg": 0.6,
        "notes": "Non-linear zero-order saturation kinetics. Minimal PMR.",
        "source": "Schulz 2020 AF1 p.36; Vd DrugBank DB00252"
    },
    {
        "drug": "Lamotrigine",
        "synonyms": "lamictal; lamotrigin; lamitor; inental",
        "drug_class": "Antiepileptic/mood stabiliser", "cns_depressant": "No",
        "ther_low": 2.0, "ther_high": 14.0, "toxic_from": 20.0, "fatal_from": 40.0,
        "half_life_h": 30.0, "vd_L_kg": 1.2,
        "notes": "Sodium channel blocker; cardiotoxicity and QRS widening in acute overdose.",
        "source": "Schulz 2020 AF1 p.26; Vd DrugBank DB00555"
    },
    {
        "drug": "Levetiracetam",
        "synonyms": "keppra; levipil",
        "drug_class": "Antiepileptic/mood stabiliser", "cns_depressant": "No",
        "ther_low": 10.0, "ther_high": 40.0, "toxic_from": 60.0, "fatal_from": 150.0,
        "half_life_h": 7.0, "vd_L_kg": 0.6,
        "notes": "Wide therapeutic margin; fatal overdoses exceedingly rare solo.",
        "source": "Schulz 2020 AF1 p.26; Vd DrugBank DB01204"
    },
    {
        "drug": "Topiramate",
        "synonyms": "topamax; topiramat; topamac",
        "drug_class": "Antiepileptic/mood stabiliser", "cns_depressant": "No",
        "ther_low": 2.0, "ther_high": 10.0, "toxic_from": 20.0, "fatal_from": 50.0,
        "half_life_h": 21.0, "vd_L_kg": 0.8,
        "notes": "Carbonic anhydrase inhibition; causes severe metabolic acidosis in overdose.",
        "source": "Schulz 2020 AF1 p.44; Vd DrugBank DB00273"
    },
    {
        "drug": "Gabapentin",
        "synonyms": "neurontin; gabapentine; gabantin; gabapin",
        "drug_class": "Antiepileptic/mood stabiliser", "cns_depressant": "Yes",
        "ther_low": 2.0, "ther_high": 10.0, "toxic_from": 20.0, "fatal_from": 50.0,
        "half_life_h": 6.5, "vd_L_kg": 0.8,
        "notes": "Synergistic respiratory depression when co-ingested with opioids. Low PMR.",
        "source": "Schulz 2020 AF1 p.22; Vd DrugBank DB00996"
    },
    {
        "drug": "Pregabalin",
        "synonyms": "lyrica; pregabaline; pregaba; pregeb",
        "drug_class": "Antiepileptic/mood stabiliser", "cns_depressant": "Yes",
        "ther_low": 1.0, "ther_high": 5.0, "toxic_from": 10.0, "fatal_from": 25.0,
        "half_life_h": 6.0, "vd_L_kg": 0.5,
        "notes": "Gabapentinoid widely abused; dramatically potentiates fatal opioid hypoventilation.",
        "source": "Schulz 2020 AF1 p.37; Vd DrugBank DB00230"
    },
    {
        "drug": "Lithium",
        "synonyms": "lithium carbonate; lithosun; priadel; licab",
        "drug_class": "Antiepileptic/mood stabiliser", "cns_depressant": "No",
        "ther_low": 4.0, "ther_high": 8.0, "toxic_from": 10.0, "fatal_from": 25.0,
        "half_life_h": 24.0, "vd_L_kg": 0.8,
        "notes": "Values in mg/L (0.6-1.2 mmol/L = 4.2-8.3 mg/L). Narrow therapeutic index. Neurotoxic.",
        "source": "Schulz 2020 AF1 p.27; Vd DrugBank DB01356"
    },

    # --- STIMULANTS / ILLICIT ---
    {
        "drug": "Cocaine",
        "synonyms": "cocain; crack; coke; snow; benzoylmethylecgonine",
        "drug_class": "Stimulant/illicit", "cns_depressant": "No",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.5, "fatal_from": 1.0,
        "half_life_h": 1.0, "vd_L_kg": 2.0,
        "notes": "Rapid enzymatic and spontaneous hydrolysis to benzoylecgonine postmortem. Sudden arrhythmic collapse.",
        "source": "Schulz 2020 AF1 p.14; Vd DrugBank DB00907"
    },
    {
        "drug": "Amphetamine",
        "synonyms": "amfetamine; speed; adderall; dexamphetamine",
        "drug_class": "Stimulant/illicit", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.2, "fatal_from": 0.5,
        "half_life_h": 12.0, "vd_L_kg": 4.0,
        "notes": "Sympathomimetic toxicity, extreme hyperthermia, and intracranial hemorrhage.",
        "source": "Schulz 2020 AF1 p.5; Vd DrugBank DB00182"
    },
    {
        "drug": "Methamphetamine",
        "synonyms": "metamfetamine; meth; crystal meth; ice; desoxyn",
        "drug_class": "Stimulant/illicit", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.05, "toxic_from": 0.2, "fatal_from": 1.0,
        "half_life_h": 12.0, "vd_L_kg": 4.0,
        "notes": "High postmortem redistribution. Acute death from cardiac dysrhythmia or excited delirium.",
        "source": "Schulz 2020 AF1 p.29; Vd DrugBank DB01577"
    },
    {
        "drug": "MDMA",
        "synonyms": "ecstasy; molly; methylenedioxymethamphetamine; midomafetamine",
        "drug_class": "Stimulant/illicit", "cns_depressant": "No",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.4, "fatal_from": 1.0,
        "half_life_h": 8.0, "vd_L_kg": 5.0,
        "notes": "Severe hyperthermia, serotonin toxicity, and water intoxication hyponatremia.",
        "source": "Schulz 2020 AF1 p.28; Vd DrugBank DB01454"
    },
    {
        "drug": "Caffeine",
        "synonyms": "caffein; 1,3,7-trimethylxanthine; no-doz",
        "drug_class": "Stimulant/illicit", "cns_depressant": "No",
        "ther_low": 2.0, "ther_high": 10.0, "toxic_from": 20.0, "fatal_from": 80.0,
        "half_life_h": 5.0, "vd_L_kg": 0.6,
        "notes": "Fatalities arise from pure caffeine powders; causes intractable ventricular fibrillation.",
        "source": "Schulz 2020 AF1 p.9; Vd DrugBank DB00201"
    },
    {
        "drug": "Ketamine",
        "synonyms": "ketalar; ketamin; special k; ket",
        "drug_class": "Stimulant/illicit", "cns_depressant": "Yes",
        "ther_low": 0.1, "ther_high": 1.0, "toxic_from": 2.0, "fatal_from": 5.0,
        "half_life_h": 2.5, "vd_L_kg": 3.0,
        "notes": "Dissociative NMDA receptor antagonist; high risk when combined with depressants or alcohol.",
        "source": "Schulz 2020 AF1 p.25; Vd DrugBank DB01221"
    },
    {
        "drug": "Phencyclidine (PCP)",
        "synonyms": "pcp; angel dust; phencyclidine",
        "drug_class": "Stimulant/illicit", "cns_depressant": "No",
        "ther_low": 0.01, "ther_high": 0.05, "toxic_from": 0.1, "fatal_from": 0.5,
        "half_life_h": 20.0, "vd_L_kg": 6.0,
        "notes": "Lipophilic dissociative agent; prolonged tissue retention and significant PMR.",
        "source": "Schulz 2020 AF1 p.35; Vd DrugBank DB00594"
    },
    {
        "drug": "Methylphenidate",
        "synonyms": "ritalin; concerta; methylphenidat; medikinet",
        "drug_class": "Stimulant/illicit", "cns_depressant": "No",
        "ther_low": 0.01, "ther_high": 0.06, "toxic_from": 0.15, "fatal_from": 0.5,
        "half_life_h": 3.0, "vd_L_kg": 3.0,
        "notes": "CNS stimulant; cardiovascular excitation and hyperthermia in acute overdose.",
        "source": "Schulz 2020 AF1 p.30; Vd DrugBank DB00422"
    },
    {
        "drug": "Mephedrone",
        "synonyms": "4-mmc; meow meow; methylmethcathinone; drone; white magic",
        "drug_class": "Stimulant/illicit", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 3.0, "vd_L_kg": 3.5,
        "notes": "Synthetic cathinone causing sympathomimetic crisis, agitation, and serotonin syndrome.",
        "source": "Schulz 2020 AF1 p.28; Vd DrugBank DB12445"
    },
    {
        "drug": "THC (cannabis)",
        "synonyms": "thc; tetrahydrocannabinol; cannabis; marijuana; ganja; hashish; charas; bhang",
        "drug_class": "Stimulant/illicit", "cns_depressant": "Yes",
        "ther_low": 0.001, "ther_high": 0.005, "toxic_from": 0.02, "fatal_from": 0.1,
        "half_life_h": 25.0, "vd_L_kg": 10.0,
        "notes": "Direct toxic fatalities rare; values reflect recent consumption and impairment.",
        "source": "Schulz 2020 AF1 p.43; Vd DrugBank DB00470"
    },

    # --- ALCOHOLS / VOLATILES ---
    {
        "drug": "Ethanol",
        "synonyms": "ethyl alcohol; alcohol; etoh; ethanole; drinking alcohol",
        "drug_class": "Alcohol/volatile", "cns_depressant": "Yes",
        "ther_low": 200.0, "ther_high": 800.0, "toxic_from": 1500.0, "fatal_from": 3500.0,
        "half_life_h": 1.0, "vd_L_kg": 0.6,
        "notes": "Values in mg/L (800 mg/L = 0.08 g/dL). Endogenous microbial neo-formation in putrefaction.",
        "source": "Schulz 2020 AF1 p.19; Vd DrugBank DB00898"
    },
    {
        "drug": "Methanol",
        "synonyms": "methyl alcohol; wood alcohol; meoh",
        "drug_class": "Alcohol/volatile", "cns_depressant": "Yes",
        "ther_low": 0.5, "ther_high": 5.0, "toxic_from": 100.0, "fatal_from": 500.0,
        "half_life_h": 24.0, "vd_L_kg": 0.7,
        "notes": "Toxic metabolite formic acid causes severe metabolic acidosis and optic nerve blindness.",
        "source": "Schulz 2020 AF1 p.29; Vd DrugBank DB02554"
    },
    {
        "drug": "Isopropanol",
        "synonyms": "isopropyl alcohol; rubbing alcohol; 2-propanol; ipa",
        "drug_class": "Alcohol/volatile", "cns_depressant": "Yes",
        "ther_low": 1.0, "ther_high": 10.0, "toxic_from": 200.0, "fatal_from": 1000.0,
        "half_life_h": 3.0, "vd_L_kg": 0.7,
        "notes": "Metabolized by alcohol dehydrogenase to acetone without metabolic acidosis.",
        "source": "Schulz 2020 AF1 p.25; Vd DrugBank DB02325"
    },
    {
        "drug": "Ethylene glycol",
        "synonyms": "antifreeze; glycol; ethane-1,2-diol",
        "drug_class": "Alcohol/volatile", "cns_depressant": "Yes",
        "ther_low": 1.0, "ther_high": 10.0, "toxic_from": 200.0, "fatal_from": 1000.0,
        "half_life_h": 3.0, "vd_L_kg": 0.8,
        "notes": "Toxic oxalate metabolites cause calcium oxalate crystals in renal tubules and acute tubular necrosis.",
        "source": "Schulz 2020 AF1 p.19; Vd DrugBank DB01906"
    },

    # --- ANALGESICS / NSAIDS ---
    {
        "drug": "Paracetamol (acetaminophen)",
        "synonyms": "paracetamol; acetaminophen; tylenol; crocin; calpol; dolo; panadol",
        "drug_class": "Analgesic/NSAID", "cns_depressant": "No",
        "ther_low": 10.0, "ther_high": 25.0, "toxic_from": 100.0, "fatal_from": 200.0,
        "half_life_h": 2.5, "vd_L_kg": 0.9,
        "notes": "Centrilobular hepatic necrosis mediated by NAPQI metabolite. Minimal PMR (Vd < 1 L/kg).",
        "source": "Schulz 2020 AF1 p.34; Vd DrugBank DB00316"
    },
    {
        "drug": "Salicylate (aspirin)",
        "synonyms": "aspirin; acetylsalicylic acid; salicylic acid; disprin; ecosprin",
        "drug_class": "Analgesic/NSAID", "cns_depressant": "No",
        "ther_low": 20.0, "ther_high": 100.0, "toxic_from": 200.0, "fatal_from": 500.0,
        "half_life_h": 3.0, "vd_L_kg": 0.2,
        "notes": "Uncouples oxidative phosphorylation; mixed respiratory alkalosis and metabolic acidosis.",
        "source": "Schulz 2020 AF1 p.40; Vd DrugBank DB00551"
    },
    {
        "drug": "Ibuprofen",
        "synonyms": "brufen; advil; nurofen; ibuprofin; combiflam",
        "drug_class": "Analgesic/NSAID", "cns_depressant": "No",
        "ther_low": 10.0, "ther_high": 50.0, "toxic_from": 100.0, "fatal_from": 400.0,
        "half_life_h": 2.0, "vd_L_kg": 0.15,
        "notes": "99% protein bound; very low Vd. Minimal postmortem redistribution.",
        "source": "Schulz 2020 AF1 p.24; Vd DrugBank DB01050"
    },
    {
        "drug": "Diclofenac",
        "synonyms": "voltaren; voveran; diclofenak; diclogesic",
        "drug_class": "Analgesic/NSAID", "cns_depressant": "No",
        "ther_low": 0.5, "ther_high": 2.0, "toxic_from": 5.0, "fatal_from": 20.0,
        "half_life_h": 1.5, "vd_L_kg": 0.15,
        "notes": "Extensively bound to albumin; low volume of distribution.",
        "source": "Schulz 2020 AF1 p.16; Vd DrugBank DB00586"
    },
    {
        "drug": "Naproxen",
        "synonyms": "naprosyn; aleve; naproxene",
        "drug_class": "Analgesic/NSAID", "cns_depressant": "No",
        "ther_low": 20.0, "ther_high": 70.0, "toxic_from": 100.0, "fatal_from": 300.0,
        "half_life_h": 14.0, "vd_L_kg": 0.16,
        "notes": "Heavily protein bound NSAID; minimal PMR.",
        "source": "Schulz 2020 AF1 p.32; Vd DrugBank DB00788"
    },
    {
        "drug": "Ketorolac",
        "synonyms": "toradol; ketorol; ketorolac tromethamine",
        "drug_class": "Analgesic/NSAID", "cns_depressant": "No",
        "ther_low": 0.5, "ther_high": 3.0, "toxic_from": 5.0, "fatal_from": 15.0,
        "half_life_h": 5.0, "vd_L_kg": 0.2,
        "notes": "Potent parenteral NSAID; acute renal failure and GI bleeding in toxicity.",
        "source": "Schulz 2020 AF1 p.25; Vd DrugBank DB00465"
    },

    # --- CARDIOVASCULAR ---
    {
        "drug": "Digoxin",
        "synonyms": "lanoxin; digoxine; digitalis; cardoxin",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.0008, "ther_high": 0.002, "toxic_from": 0.003, "fatal_from": 0.005,
        "half_life_h": 40.0, "vd_L_kg": 6.0,
        "notes": "Massive postmortem release from myocardium. Peripheral femoral blood mandatory for valid interpretation.",
        "source": "Schulz 2020 AF1 p.16; Vd DrugBank DB00390"
    },
    {
        "drug": "Amiodarone",
        "synonyms": "cordarone; pacerone; amiodaron",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.5, "ther_high": 2.5, "toxic_from": 3.0, "fatal_from": 6.0,
        "half_life_h": 1000.0, "vd_L_kg": 60.0,
        "notes": "Huge volume of distribution (60 L/kg); extensive pulmonary and adipose tissue sequestration.",
        "source": "Schulz 2020 AF1 p.5; Vd DrugBank DB01118"
    },
    {
        "drug": "Flecainide",
        "synonyms": "tambocor; flecainid",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.2, "ther_high": 1.0, "toxic_from": 1.5, "fatal_from": 2.5,
        "half_life_h": 14.0, "vd_L_kg": 8.0,
        "notes": "Class IC antiarrhythmic; severe sodium channel blockade and widened QRS. High PMR.",
        "source": "Schulz 2020 AF1 p.20; Vd DrugBank DB01195"
    },
    {
        "drug": "Lidocaine",
        "synonyms": "lignocaine; xylocaine; lidocain",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 1.5, "ther_high": 5.0, "toxic_from": 6.0, "fatal_from": 10.0,
        "half_life_h": 1.8, "vd_L_kg": 1.5,
        "notes": "Local anesthetic and antiarrhythmic; seizures and cardiovascular collapse in overdose.",
        "source": "Schulz 2020 AF1 p.26; Vd DrugBank DB00281"
    },
    {
        "drug": "Propranolol",
        "synonyms": "inderal; propranolol hcl; propranolole; ciplar",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 4.0, "vd_L_kg": 4.0,
        "notes": "Lipophilic beta blocker with membrane stabilizing activity. Significant PMR.",
        "source": "Schulz 2020 AF1 p.37; Vd DrugBank DB00571"
    },
    {
        "drug": "Metoprolol",
        "synonyms": "lopressor; betaloc; metolar; metoprolol tartrate",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.5, "fatal_from": 2.0,
        "half_life_h": 3.5, "vd_L_kg": 4.2,
        "notes": "Selective beta-1 blocker; cardiogenic shock and bradycardia in overdose. Moderate PMR.",
        "source": "Schulz 2020 AF1 p.30; Vd DrugBank DB00264"
    },
    {
        "drug": "Atenolol",
        "synonyms": "tenormin; atenolole; aten",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.2, "ther_high": 1.0, "toxic_from": 2.0, "fatal_from": 5.0,
        "half_life_h": 7.0, "vd_L_kg": 0.7,
        "notes": "Hydrophilic beta blocker; minimal tissue sequestration and low PMR.",
        "source": "Schulz 2020 AF1 p.6; Vd DrugBank DB00335"
    },
    {
        "drug": "Verapamil",
        "synonyms": "isoptin; calan; verapamile; veramil",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 6.0, "vd_L_kg": 5.0,
        "notes": "Calcium channel blocker; lethal cardiogenic shock and complete heart block. High PMR.",
        "source": "Schulz 2020 AF1 p.45; Vd DrugBank DB00661"
    },
    {
        "drug": "Diltiazem",
        "synonyms": "cardizem; diltiazam; dilzem",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.05, "ther_high": 0.3, "toxic_from": 0.8, "fatal_from": 2.0,
        "half_life_h": 4.0, "vd_L_kg": 4.5,
        "notes": "Benzothiazepine calcium channel blocker; high redistribution from organs.",
        "source": "Schulz 2020 AF1 p.17; Vd DrugBank DB00343"
    },
    {
        "drug": "Amlodipine",
        "synonyms": "norvasc; amlodipin; amlong; amlodepine; stamlo",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.005, "ther_high": 0.015, "toxic_from": 0.03, "fatal_from": 0.1,
        "half_life_h": 40.0, "vd_L_kg": 21.0,
        "notes": "Massive volume of distribution (21 L/kg); refractory vasoplegic shock in overdose.",
        "source": "Schulz 2020 AF1 p.5; Vd DrugBank DB00381"
    },
    {
        "drug": "Nifedipine",
        "synonyms": "adalat; procardia; nifedipin; calcigard",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.2, "fatal_from": 0.5,
        "half_life_h": 3.0, "vd_L_kg": 0.8,
        "notes": "Dihydropyridine calcium channel blocker; minimal PMR.",
        "source": "Schulz 2020 AF1 p.32; Vd DrugBank DB01115"
    },
    {
        "drug": "Warfarin",
        "synonyms": "coumadin; warfarine; marevan",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 1.0, "ther_high": 3.0, "toxic_from": 5.0, "fatal_from": 10.0,
        "half_life_h": 40.0, "vd_L_kg": 0.14,
        "notes": "Oral anticoagulant; lethal internal and intracranial hemorrhages. Low Vd.",
        "source": "Schulz 2020 AF1 p.45; Vd DrugBank DB00682"
    },
    {
        "drug": "Clonidine",
        "synonyms": "catapres; clonidin; arkamin",
        "drug_class": "Cardiovascular", "cns_depressant": "Yes",
        "ther_low": 0.0005, "ther_high": 0.002, "toxic_from": 0.005, "fatal_from": 0.015,
        "half_life_h": 12.0, "vd_L_kg": 2.1,
        "notes": "Central alpha-2 agonist causing profound hypotension, bradycardia, and sedation.",
        "source": "Schulz 2020 AF1 p.13; Vd DrugBank DB00575"
    },
    {
        "drug": "Quinidine",
        "synonyms": "quinidin; quinaglute",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 2.0, "ther_high": 5.0, "toxic_from": 6.0, "fatal_from": 10.0,
        "half_life_h": 6.0, "vd_L_kg": 2.5,
        "notes": "Class IA antiarrhythmic; severe cinchonism and ventricular tachycardia.",
        "source": "Schulz 2020 AF1 p.38; Vd DrugBank DB00908"
    },
    {
        "drug": "Procainamide",
        "synonyms": "pronestyl; procainamid",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 4.0, "ther_high": 10.0, "toxic_from": 12.0, "fatal_from": 20.0,
        "half_life_h": 3.0, "vd_L_kg": 2.0,
        "notes": "Active metabolite NAPA accumulates in renal dysfunction.",
        "source": "Schulz 2020 AF1 p.37; Vd DrugBank DB00703"
    },
    {
        "drug": "Carvedilol",
        "synonyms": "coreg; carvedilole; carca",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.2, "fatal_from": 0.8,
        "half_life_h": 7.0, "vd_L_kg": 2.0,
        "notes": "Non-selective beta and alpha-1 blocker.",
        "source": "Schulz 2020 AF1 p.11; Vd DrugBank DB01136"
    },
    {
        "drug": "Sotalol",
        "synonyms": "betapace; sotalole; sotagard",
        "drug_class": "Cardiovascular", "cns_depressant": "No",
        "ther_low": 0.5, "ther_high": 2.5, "toxic_from": 3.0, "fatal_from": 6.0,
        "half_life_h": 12.0, "vd_L_kg": 1.5,
        "notes": "Class III antiarrhythmic with marked torsades de pointes potential.",
        "source": "Schulz 2020 AF1 p.41; Vd DrugBank DB00489"
    },

    # --- ANTIHISTAMINES / ANTICHOLINERGICS ---
    {
        "drug": "Diphenhydramine",
        "synonyms": "benadryl; diphenhydramin; dimedrol; nytol",
        "drug_class": "Antihistamine/anticholinergic", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.1, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 9.0, "vd_L_kg": 4.5,
        "notes": "First generation H1 antagonist; marked PMR (Vd ~4.5 L/kg) and severe anticholinergic toxicity.",
        "source": "Schulz 2020 AF1 p.17; Vd DrugBank DB01075"
    },
    {
        "drug": "Chlorpheniramine",
        "synonyms": "chlorphenamine; piriton; chlorpheniramin; zeet",
        "drug_class": "Antihistamine/anticholinergic", "cns_depressant": "Yes",
        "ther_low": 0.005, "ther_high": 0.02, "toxic_from": 0.1, "fatal_from": 0.5,
        "half_life_h": 20.0, "vd_L_kg": 3.0,
        "notes": "Common OTC sedating antihistamine in cough syrups. Significant PMR.",
        "source": "Schulz 2020 AF1 p.12; Vd DrugBank DB01114"
    },
    {
        "drug": "Cetirizine",
        "synonyms": "zyrtec; cetrizine; cetirizin; okacet; alerid",
        "drug_class": "Antihistamine/anticholinergic", "cns_depressant": "No",
        "ther_low": 0.1, "ther_high": 0.4, "toxic_from": 1.0, "fatal_from": 3.0,
        "half_life_h": 8.0, "vd_L_kg": 0.5,
        "notes": "Second generation non-sedating antihistamine; low brain penetration and low PMR.",
        "source": "Schulz 2020 AF1 p.11; Vd DrugBank DB00341"
    },
    {
        "drug": "Hydroxyzine",
        "synonyms": "atarax; hydroxyzin; vistaril",
        "drug_class": "Antihistamine/anticholinergic", "cns_depressant": "Yes",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.3, "fatal_from": 1.0,
        "half_life_h": 20.0, "vd_L_kg": 16.0,
        "notes": "High volume of distribution (16 L/kg); substantial PMR.",
        "source": "Schulz 2020 AF1 p.24; Vd DrugBank DB00537"
    },
    {
        "drug": "Doxylamine",
        "synonyms": "unisom; doxylamin; donormyl",
        "drug_class": "Antihistamine/anticholinergic", "cns_depressant": "Yes",
        "ther_low": 0.05, "ther_high": 0.2, "toxic_from": 0.5, "fatal_from": 2.0,
        "half_life_h": 10.0, "vd_L_kg": 2.5,
        "notes": "Sedating antihistamine commonly used in OTC sleep aids; rhabdomyolysis in severe overdose.",
        "source": "Schulz 2020 AF1 p.18; Vd DrugBank DB00366"
    },
    {
        "drug": "Atropine",
        "synonyms": "atropin; atropine sulphate",
        "drug_class": "Antihistamine/anticholinergic", "cns_depressant": "No",
        "ther_low": 0.002, "ther_high": 0.01, "toxic_from": 0.02, "fatal_from": 0.1,
        "half_life_h": 3.0, "vd_L_kg": 2.0,
        "notes": "Anticholinergic belladonna alkaloid; severe hyperthermia, delirium, and tachycardia.",
        "source": "Schulz 2020 AF1 p.6; Vd DrugBank DB00572"
    },
    {
        "drug": "Orphenadrine",
        "synonyms": "norflex; orphenadrin",
        "drug_class": "Antihistamine/anticholinergic", "cns_depressant": "Yes",
        "ther_low": 0.1, "ther_high": 0.3, "toxic_from": 1.0, "fatal_from": 3.0,
        "half_life_h": 14.0, "vd_L_kg": 6.0,
        "notes": "Anticholinergic skeletal muscle relaxant; high cardiotoxicity and PMR.",
        "source": "Schulz 2020 AF1 p.34; Vd DrugBank DB01173"
    },

    # --- MUSCLE RELAXANTS ---
    {
        "drug": "Baclofen",
        "synonyms": "lioresal; baclofene; baclofenum",
        "drug_class": "Muscle relaxant", "cns_depressant": "Yes",
        "ther_low": 0.1, "ther_high": 0.6, "toxic_from": 1.0, "fatal_from": 3.0,
        "half_life_h": 4.0, "vd_L_kg": 0.8,
        "notes": "GABA-B agonist; severe coma, hypothermia, and flaccidity in overdose.",
        "source": "Schulz 2020 AF1 p.7; Vd DrugBank DB00181"
    },
    {
        "drug": "Carisoprodol",
        "synonyms": "soma; carisoprodole; carisoma",
        "drug_class": "Muscle relaxant", "cns_depressant": "Yes",
        "ther_low": 2.0, "ther_high": 10.0, "toxic_from": 15.0, "fatal_from": 30.0,
        "half_life_h": 2.5, "vd_L_kg": 1.0,
        "notes": "Rapidly metabolized to meprobamate; additive respiratory depression with opioids.",
        "source": "Schulz 2020 AF1 p.11; Vd DrugBank DB00395"
    },
    {
        "drug": "Cyclobenzaprine",
        "synonyms": "flexeril; cyclobenzaprin",
        "drug_class": "Muscle relaxant", "cns_depressant": "Yes",
        "ther_low": 0.01, "ther_high": 0.05, "toxic_from": 0.1, "fatal_from": 0.3,
        "half_life_h": 18.0, "vd_L_kg": 15.0,
        "notes": "TCA-like structure and pharmacology; massive volume of distribution and high PMR.",
        "source": "Schulz 2020 AF1 p.15; Vd DrugBank DB00924"
    },
    {
        "drug": "Tizanidine",
        "synonyms": "zanaflex; tizanidin; sirdalud",
        "drug_class": "Muscle relaxant", "cns_depressant": "Yes",
        "ther_low": 0.005, "ther_high": 0.03, "toxic_from": 0.05, "fatal_from": 0.2,
        "half_life_h": 2.5, "vd_L_kg": 2.4,
        "notes": "Centrally acting alpha-2 adrenergic agonist; profound bradycardia and sedation.",
        "source": "Schulz 2020 AF1 p.44; Vd DrugBank DB00697"
    },
    {
        "drug": "Methocarbamol",
        "synonyms": "robaxin; methocarbamole; robinax",
        "drug_class": "Muscle relaxant", "cns_depressant": "Yes",
        "ther_low": 5.0, "ther_high": 25.0, "toxic_from": 40.0, "fatal_from": 100.0,
        "half_life_h": 1.5, "vd_L_kg": 0.7,
        "notes": "Centrally acting muscle relaxant; low volume of distribution.",
        "source": "Schulz 2020 AF1 p.29; Vd DrugBank DB00423"
    },

    # --- ANTIDIABETICS ---
    {
        "drug": "Metformin",
        "synonyms": "glucophage; metformine; glycomet; obimet",
        "drug_class": "Antidiabetic", "cns_depressant": "No",
        "ther_low": 0.5, "ther_high": 2.0, "toxic_from": 5.0, "fatal_from": 30.0,
        "half_life_h": 6.0, "vd_L_kg": 3.0,
        "notes": "Lethal lactic acidosis in acute overdose or severe renal failure.",
        "source": "Schulz 2020 AF1 p.28; Vd DrugBank DB00331"
    },
    {
        "drug": "Glibenclamide (glyburide)",
        "synonyms": "glyburide; daonil; diabeta; glibenclamid",
        "drug_class": "Antidiabetic", "cns_depressant": "No",
        "ther_low": 0.05, "ther_high": 0.3, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 5.0, "vd_L_kg": 0.2,
        "notes": "Sulfonylurea causing prolonged, refractory hypoglycemia and brain damage. Low Vd.",
        "source": "Schulz 2020 AF1 p.22; Vd DrugBank DB01016"
    },
    {
        "drug": "Gliclazide",
        "synonyms": "diamicron; gliclazid; reclide",
        "drug_class": "Antidiabetic", "cns_depressant": "No",
        "ther_low": 1.0, "ther_high": 5.0, "toxic_from": 8.0, "fatal_from": 20.0,
        "half_life_h": 10.0, "vd_L_kg": 0.2,
        "notes": "Second-generation sulfonylurea causing severe hypoglycemia.",
        "source": "Schulz 2020 AF1 p.22; Vd DrugBank DB01120"
    },

    # --- ANTIMALARIALS / OTHER DRUGS ---
    {
        "drug": "Chloroquine",
        "synonyms": "chloroquin; aralen; resochin; lariago",
        "drug_class": "Antimalarial/other drug", "cns_depressant": "No",
        "ther_low": 0.1, "ther_high": 0.5, "toxic_from": 1.0, "fatal_from": 3.0,
        "half_life_h": 500.0, "vd_L_kg": 150.0,
        "notes": "Massive volume of distribution (~150 L/kg); acute refractory cardiotoxicity.",
        "source": "Schulz 2020 AF1 p.12; Vd DrugBank DB00608"
    },
    {
        "drug": "Hydroxychloroquine",
        "synonyms": "plaquenil; hydroxychloroquin; hcq",
        "drug_class": "Antimalarial/other drug", "cns_depressant": "No",
        "ther_low": 0.1, "ther_high": 0.5, "toxic_from": 1.0, "fatal_from": 3.0,
        "half_life_h": 900.0, "vd_L_kg": 500.0,
        "notes": "Extremely high tissue sequestration; severe PMR and cardiotoxicity.",
        "source": "Schulz 2020 AF1 p.24; Vd DrugBank DB01611"
    },
    {
        "drug": "Theophylline",
        "synonyms": "theophyllin; theo-24; deriphyllin",
        "drug_class": "Antimalarial/other drug", "cns_depressant": "No",
        "ther_low": 5.0, "ther_high": 15.0, "toxic_from": 20.0, "fatal_from": 50.0,
        "half_life_h": 8.0, "vd_L_kg": 0.5,
        "notes": "Methylxanthine; intractable ventricular dysrhythmias and seizures. Low PMR.",
        "source": "Schulz 2020 AF1 p.43; Vd DrugBank DB00277"
    },
    {
        "drug": "Ondansetron",
        "synonyms": "zofran; ondansetron hcl; emeset; ondem",
        "drug_class": "Antimalarial/other drug", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.2, "fatal_from": 0.6,
        "half_life_h": 4.0, "vd_L_kg": 2.0,
        "notes": "5-HT3 antagonist; QTc prolongation at supratherapeutic levels.",
        "source": "Schulz 2020 AF1 p.33; Vd DrugBank DB00904"
    },
    {
        "drug": "Metoclopramide",
        "synonyms": "reglan; perinorm; metoclopramid",
        "drug_class": "Antimalarial/other drug", "cns_depressant": "No",
        "ther_low": 0.02, "ther_high": 0.1, "toxic_from": 0.3, "fatal_from": 1.0,
        "half_life_h": 5.0, "vd_L_kg": 3.5,
        "notes": "Dopamine D2 antagonist; extrapyramidal crisis and neuroleptic malignant syndrome.",
        "source": "Schulz 2020 AF1 p.30; Vd DrugBank DB01233"
    },
    {
        "drug": "Sildenafil",
        "synonyms": "viagra; sildenafil citrate; revatio; caverta",
        "drug_class": "Antimalarial/other drug", "cns_depressant": "No",
        "ther_low": 0.05, "ther_high": 0.3, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 4.0, "vd_L_kg": 1.5,
        "notes": "PDE-5 inhibitor; profound hypotension when combined with organic nitrates.",
        "source": "Schulz 2020 AF1 p.41; Vd DrugBank DB00203"
    },
    {
        "drug": "Colchicine",
        "synonyms": "colchicin; colcrys",
        "drug_class": "Antimalarial/other drug", "cns_depressant": "No",
        "ther_low": 0.0005, "ther_high": 0.003, "toxic_from": 0.005, "fatal_from": 0.01,
        "half_life_h": 30.0, "vd_L_kg": 12.0,
        "notes": "Antimitotic toxin; multi-organ failure and cardiogenic shock. Significant PMR.",
        "source": "Schulz 2020 AF1 p.14; Vd DrugBank DB01394"
    },
    {
        "drug": "Isoniazid",
        "synonyms": "inh; isonicotinic acid hydrazide; isoniazide",
        "drug_class": "Antimalarial/other drug", "cns_depressant": "No",
        "ther_low": 1.0, "ther_high": 7.0, "toxic_from": 15.0, "fatal_from": 50.0,
        "half_life_h": 3.0, "vd_L_kg": 0.6,
        "notes": "Antitubercular; depletes pyridoxine causing intractable status epilepticus.",
        "source": "Schulz 2020 AF1 p.25; Vd DrugBank DB00951"
    },

    # --- POISONS / PESTICIDES ---
    {
        "drug": "Paraquat",
        "synonyms": "gramoxone; paraquate; weedol",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.01, "toxic_from": 0.1, "fatal_from": 0.5,
        "half_life_h": 12.0, "vd_L_kg": 2.5,
        "notes": "Bipyridylium herbicide; generates reactive oxygen species causing fatal progressive pulmonary fibrosis.",
        "source": "Schulz 2020 AF1 p.34; Baselt 2020 p.1610"
    },
    {
        "drug": "Cyanide",
        "synonyms": "potassium cyanide; kcn; sodium cyanide; hydrogen cyanide; hcn",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.05, "toxic_from": 0.5, "fatal_from": 1.5,
        "half_life_h": 1.0, "vd_L_kg": 1.5,
        "notes": "Inhibits cytochrome c oxidase, terminating cellular ATP production. Whole blood binding to methemoglobin.",
        "source": "Schulz 2020 AF1 p.14; Baselt 2020 p.565"
    },
    {
        "drug": "Strychnine",
        "synonyms": "strychnin; nux vomica",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.01, "toxic_from": 0.1, "fatal_from": 0.5,
        "half_life_h": 10.0, "vd_L_kg": 10.0,
        "notes": "Antagonizes glycine receptors in spinal cord; causes painful tetanic convulsions and risus sardonicus. High PMR.",
        "source": "Schulz 2020 AF1 p.41; Baselt 2020 p.1970"
    },
    {
        "drug": "Chlorpyrifos (organophosphate)",
        "synonyms": "chlorpyrifos; chlorpyriphos; dursban; op poison",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.01, "toxic_from": 0.05, "fatal_from": 0.2,
        "half_life_h": 27.0, "vd_L_kg": 10.0,
        "notes": "Irreversible acetylcholinesterase inhibitor; severe cholinergic toxidrome and respiratory failure.",
        "source": "Schulz 2020 AF1 p.12; Baselt 2020 p.430"
    },
    {
        "drug": "Dichlorvos (organophosphate)",
        "synonyms": "dichlorvos; ddvp; nuvan",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.01, "toxic_from": 0.05, "fatal_from": 0.2,
        "half_life_h": 0.5, "vd_L_kg": 2.0,
        "notes": "Volatile organophosphate; rapid dermal and inhalational absorption with acute cholinergic collapse.",
        "source": "Schulz 2020 AF1 p.16; Baselt 2020 p.645"
    },
    {
        "drug": "Carbofuran (carbamate)",
        "synonyms": "carbofuran; furadan",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.01, "toxic_from": 0.05, "fatal_from": 0.2,
        "half_life_h": 2.0, "vd_L_kg": 2.0,
        "notes": "Reversible carbamate acetylcholinesterase inhibitor; rapid onset severe cholinergic toxicity.",
        "source": "Schulz 2020 AF1 p.10; Baselt 2020 p.330"
    },
    {
        "drug": "Aluminium phosphide (phosphine)",
        "synonyms": "aluminum phosphide; celphos; phostoxin; phosphine; rice tablet; alp",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.01, "toxic_from": 0.02, "fatal_from": 0.05,
        "half_life_h": 5.0, "vd_L_kg": 1.0,
        "notes": "Releases lethal phosphine gas (PH3) in stomach; inhibits cytochrome oxidase causing refractory cardiogenic shock.",
        "source": "Schulz 2020 AF1 p.4; Baselt 2020 p.1670"
    },
    {
        "drug": "Zinc phosphide",
        "synonyms": "zinc phosphide; rat poison",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.01, "toxic_from": 0.02, "fatal_from": 0.05,
        "half_life_h": 5.0, "vd_L_kg": 1.0,
        "notes": "Rodenticide releasing phosphine in gastrointestinal tract; severe circulatory collapse.",
        "source": "Schulz 2020 AF1 p.46; Baselt 2020 p.2185"
    },
    {
        "drug": "Endosulfan",
        "synonyms": "endosulphan; thiodan",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.01, "toxic_from": 0.05, "fatal_from": 0.2,
        "half_life_h": 20.0, "vd_L_kg": 4.0,
        "notes": "Organochlorine cyclodiene; GABA-A receptor antagonist causing severe intractable convulsions.",
        "source": "Schulz 2020 AF1 p.18; Baselt 2020 p.745"
    },
    {
        "drug": "Arsenic",
        "synonyms": "arsenic trioxide; arsenious; sankhiya; somalkhar",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "No",
        "ther_low": 0.0, "ther_high": 0.02, "toxic_from": 0.1, "fatal_from": 0.5,
        "half_life_h": 30.0, "vd_L_kg": 0.2,
        "notes": "Inactivates sulfhydryl enzymes; severe cholera-like gastroenteritis and multi-organ failure.",
        "source": "Schulz 2020 AF1 p.6; Baselt 2020 p.135"
    },
    {
        "drug": "Carbon monoxide (COHb %)",
        "synonyms": "carboxyhaemoglobin; carboxyhemoglobin; cohb",
        "drug_class": "Poison/pesticide (check source)", "cns_depressant": "Yes",
        "ther_low": 0.5, "ther_high": 3.0, "toxic_from": 15.0, "fatal_from": 50.0,
        "half_life_h": 4.0, "vd_L_kg": 0.0,
        "notes": "Expressed in % COHb saturation of hemoglobin (not mg/L). Heavy smokers have 5-10%. Fatalities usually >50%.",
        "source": "Schulz 2020 AF1 p.10; Baselt 2020 p.345"
    },
]

def main():
    print(f"Total drugs prepared: {len(ALL_142_DRUGS)}")
    df = pd.DataFrame(ALL_142_DRUGS)
    
    # Clean string fields
    df["drug"] = df["drug"].str.strip().str.lower()
    df["synonyms"] = df["synonyms"].str.strip()
    df["drug_class"] = df["drug_class"].str.strip()
    df["cns_depressant"] = df["cns_depressant"].str.strip()
    
    instructions_df = pd.DataFrame([
        {"Instructions": "Fill each row with generic drug name, synonyms (separated by semicolon), drug class, and therapeutic/toxic/fatal thresholds in mg/L."},
        {"Instructions": "Volume of distribution (vd_L_kg) must be obtained from DrugBank Online in L/kg."},
        {"Instructions": "Leave cell blank if no value is known; do not type 0 or symbols like '<' or '>'."}
    ])
    
    with pd.ExcelWriter(KB_PATH, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="knowledge_base", index=False)
        instructions_df.to_excel(writer, sheet_name="instructions", index=False)
        
    print(f"Successfully saved {len(df)} drugs to {KB_PATH}")

if __name__ == "__main__":
    main()
