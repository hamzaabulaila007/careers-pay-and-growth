# Takes the two raw BLS files and makes one tidy csv with my 12 occupations.
# Run collect.py first.

import zipfile

import pandas as pd

# the 12 occupations I picked, spread across a few fields students actually go into
OCCUPATIONS = {
    "15-1252": "Software Developers",
    "15-2051": "Data Scientists",
    "15-1212": "Information Security Analysts",
    "11-3021": "Computer and Information Systems Managers",
    "13-2011": "Accountants and Auditors",
    "13-2051": "Financial and Investment Analysts",
    "13-1111": "Management Analysts",
    "11-2021": "Marketing Managers",
    "27-3031": "Public Relations Specialists",
    "29-1141": "Registered Nurses",
    "17-2051": "Civil Engineers",
    "25-2021": "Elementary School Teachers",
}


def find_col(df, phrase):
    """BLS writes 2025-35 with an en dash, which is easy to get wrong when I
    type it out, so I just look for the column that contains the words."""
    for c in df.columns:
        if phrase.lower() in str(c).lower():
            return c
    raise KeyError(phrase)


# --- wages, from the OEWS zip ---
with zipfile.ZipFile("data/raw/oesm25nat.zip") as z:
    inner = [n for n in z.namelist() if n.endswith(".xlsx")][0]
    wages = pd.read_excel(z.open(inner))

wages = wages[["OCC_CODE", "TOT_EMP", "A_MEDIAN"]]

# --- projections, Table 1.2: growth, openings, education ---
t12 = pd.read_excel("data/raw/occupation.xlsx", sheet_name="Table 1.2", header=1)
proj = pd.DataFrame({
    "OCC_CODE": t12[find_col(t12, "Matrix code")],
    "growth_pct": t12[find_col(t12, "change, percent")],
    "annual_openings": t12[find_col(t12, "openings")],
    "education": t12[find_col(t12, "Typical education")],
})

# --- separations, Table 1.10: WHY those openings exist ---
# This is the sheet the whole project turned out to hinge on. BLS splits every
# opening into new jobs, people retiring, and people switching to a different job.
t110 = pd.read_excel("data/raw/occupation.xlsx", sheet_name="Table 1.10", header=1)
seps = pd.DataFrame({
    "OCC_CODE": t110[find_col(t110, "Matrix code")],
    "emp_change": t110[find_col(t110, "change, numeric")],
    "exit_rate": t110[find_col(t110, "exit rate")],
    "quit_rate": t110[find_col(t110, "transfer rate")],
    "exits_yr": t110[find_col(t110, "Labor force exits,")],
    "transfers_yr": t110[find_col(t110, "Occupational transfers,")],
})

# --- join all three on the occupation code ---
df = wages.merge(proj, on="OCC_CODE").merge(seps, on="OCC_CODE")
df = df[df["OCC_CODE"].isin(OCCUPATIONS)].copy()
df["occupation"] = df["OCC_CODE"].map(OCCUPATIONS)

# everything comes out of excel as text sometimes, so force the numbers to be numbers
df["median_wage"] = pd.to_numeric(df["A_MEDIAN"], errors="coerce")
df["employment"] = pd.to_numeric(df["TOT_EMP"], errors="coerce")
for c in ["growth_pct", "annual_openings", "emp_change",
          "exit_rate", "quit_rate", "exits_yr", "transfers_yr"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# --- the three reasons an opening exists ---
# A shrinking job adds no seats, so I floor the new seats at zero instead of
# letting it go negative. Teachers are the only one that hits this.
df["new_seats_yr"] = df["emp_change"].clip(lower=0) / 10
total = df["new_seats_yr"] + df["exits_yr"] + df["transfers_yr"]
df["pct_new"] = df["new_seats_yr"] / total * 100
df["pct_retire"] = df["exits_yr"] / total * 100
df["pct_quit"] = df["transfers_yr"] / total * 100

tidy = df[["OCC_CODE", "occupation", "median_wage", "employment", "growth_pct",
           "annual_openings", "education", "emp_change", "new_seats_yr",
           "exits_yr", "transfers_yr", "exit_rate", "quit_rate",
           "pct_new", "pct_retire", "pct_quit"]]
tidy = tidy.rename(columns={"OCC_CODE": "soc_code"}).sort_values("pct_new", ascending=False)
tidy = tidy.round(3)

tidy.to_csv("data/careers_clean.csv", index=False)

print("rows:", len(tidy), "of", len(OCCUPATIONS), "I asked for")
print("missing values per column:")
print(tidy.isna().sum().to_string())
print()
# sanity check: the three reasons should add back up to the openings BLS publishes
check = (tidy["new_seats_yr"] + tidy["exits_yr"] + tidy["transfers_yr"]) - tidy["annual_openings"]
print("biggest gap between my 3 parts and the published openings total:",
      round(check.abs().max(), 2), "thousand per year")
print()
print(tidy[["occupation", "median_wage", "annual_openings",
            "pct_new", "pct_retire", "pct_quit", "quit_rate"]].to_string(index=False))
