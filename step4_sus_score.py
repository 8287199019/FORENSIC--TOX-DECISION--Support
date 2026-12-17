"""
STEP 4 - Usability score (System Usability Scale, SUS) from your Google Form.
Before running:
 1. In Google Forms open Responses -> the green Sheets icon -> File -> Download -> CSV.
 2. Rename the downloaded file to sus_responses.csv and put it in this folder.
 3. The 10 SUS questions in your form must start with Q1, Q2, ... Q10
 (for example "Q1. I think that I would like to use this system frequently").
 Answers must be 1 (Strongly disagree) to 5 (Strongly agree).

How to run:
 python step4_sus_score.py

SUS scoring (Brooke, 1996):
 odd questions (1,3,5,7,9): score - 1
 even questions (2,4,6,8,10): 5 - score
 add the ten numbers and multiply by 2.5 -> a value from 0 to 100 per person
"""
import os
import re
import pandas as pd

OUT = "outputs"
os.makedirs(OUT, exist_ok=True)
df = pd.read_csv("sus_responses.csv")

qcols = {}
for col in df.columns:
    m = re.match(r"\s*Q\s*(\d+)", str(col), flags=re.IGNORECASE)
    if m and 1 <= int(m.group(1)) <= 10:
        qcols[int(m.group(1))] = col

if len(qcols) != 10:
    raise SystemExit(f"Found {len(qcols)} SUS questions, need 10. Make sure headings start with Q1 ... Q10.")

answers = pd.DataFrame({k: pd.to_numeric(df[qcols[k]], errors="coerce") for k in range(1, 11)})
complete = answers.dropna()
print(f"Responses: {len(df)} complete: {len(complete)}")

contrib = pd.DataFrame({k: (complete[k] - 1) if k % 2 == 1 else (5 - complete[k]) for k in range(1, 11)})
complete = complete.assign(SUS=contrib.sum(axis=1) * 2.5)
complete.to_csv(os.path.join(OUT, "sus_scores.csv"), index_label="respondent")

s = complete["SUS"]
summary = (f"Participants: {len(s)}\nMean SUS: {s.mean():.1f}\nSD: {s.std():.1f}\n"
           f"Median: {s.median():.1f}\nMin-Max: {s.min():.1f} - {s.max():.1f}\n"
           "A score of about 68 is commonly cited as average usability (Sauro, 2011).")
print(summary)
with open(os.path.join(OUT, "sus_summary.txt"), "w", encoding="utf-8") as f:
    f.write(summary)

print("\nDONE. Saved outputs/sus_scores.csv and outputs/sus_summary.txt")
