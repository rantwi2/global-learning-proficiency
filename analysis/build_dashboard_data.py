"""Build the single tidy table behind the Tableau dashboard from the repository files.

Run from the repository root:  python analysis/build_dashboard_data.py
Needs: pandas, openpyxl
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PISA = ROOT / "Global_Analysis" / "PISA_2025"
COLS = ["Panel", "Category", "Series", "Code", "Subject", "Level", "Value", "Value2", "Year"]
SUBJECTS = {"MATH": "Mathematics", "READ": "Reading"}
LEVELS = {"PRIMARY": "End of primary", "LOWERSEC": "Lower secondary"}
rows = []


def add(panel, category=None, series=None, code=None, subject=None, level=None, value=None, value2=None, year=None):
    rows.append([panel, category, series, code, subject, level, value, value2, year])


regions_of = pd.read_csv(ROOT / "SDG_REGION.csv")
africa = set(regions_of.loc[regions_of.REGION_ID == "UNICEF: Africa", "COUNTRY_ID"])
assert len(africa) == 54, "Africa country list not found"

# 1. Latest result per country since 2015 (both sexes), for the maps and the Africa chart
nat = pd.read_csv(ROOT / "Learning_Proficiency_National_Enriched.csv")
nat = nat[nat.YEAR >= 2015].sort_values("YEAR").groupby(["INDICATOR_ID", "COUNTRY_ID"]).tail(1)
for r in nat.itertuples():
    parts = r.INDICATOR_ID.split(".")
    if len(parts) != 2 or parts[1] not in LEVELS:
        continue
    args = dict(category=r.COUNTRY_NAME, code=r.COUNTRY_ID, subject=SUBJECTS[parts[0]],
                level=LEVELS[parts[1]], value=r.VALUE, year=r.YEAR)
    add("world_map", **args)
    if r.COUNTRY_ID in africa:
        add("africa_map", series="Ghana" if r.COUNTRY_ID == "GHA" else "Other African countries", **args)

# 2. UNESCO's own regional and world estimates
reg = pd.read_csv(ROOT / "Regional_Latest_Learning_Results.csv")
short = {"SDG: World": "World", "SDG: Sub-Saharan Africa": "Sub-Saharan Africa",
         "SDG: Northern Africa and Western Asia": "N. Africa and W. Asia",
         "SDG: Central and Southern Asia": "Central and Southern Asia",
         "SDG: Latin America and the Caribbean": "Latin America and Caribbean",
         "SDG: Eastern and South-Eastern Asia": "East and South-East Asia",
         "SDG: Oceania": "Oceania", "SDG: Europe and Northern America": "Europe and N. America"}
for _, r in reg.iterrows():
    name = short.get(r.region_id)
    if not name:
        continue
    for code, subject in SUBJECTS.items():
        add("regions", name, subject, subject=subject, level="End of primary", value=r[f"{code}.PRIMARY"], year=2024)
        if name == "World":
            for lv, level in LEVELS.items():
                add("kpi", f"{subject}, {level.lower()}", subject=subject, level=level, value=r[f"{code}.{lv}"], year=2024)

# 3. Ghana 2024
gh = pd.read_csv(ROOT / "Ghana_2024_Learning_Outcomes_Summary.csv")
for _, r in gh.iterrows():
    label = r["Assessment"].replace("Mathematics - ", "Maths, ").replace("Reading - ", "Reading, ")
    add("ghana", label, "Girls", value=r["Female"], year=2024)
    add("ghana", label, "Boys", value=r["Male"], year=2024)

# 4. PISA 2025 and World Bank indicators
av = pd.read_csv(PISA / "African_vs_Global_PISA_2025.csv")
for r in av.itertuples():
    add("pisa_gap", r.Subject, "5 African countries", value=r.African_5_Country_Mean, year=2025)
    add("pisa_gap", r.Subject, "All 86 countries", value=r.All_86_Country_Mean, year=2025)

wb = pd.read_csv(PISA / "PISA_WorldBank_Combined.csv")
for r in wb.itertuples():
    group = "African country" if r.COUNTRY_ID in africa else "Other country"
    add("gdp", r.COUNTRY_NAME_EN, group, r.COUNTRY_ID, value=r.GDP_PER_CAPITA_PPP_VALUE, value2=r.MATHEMATICS)
    add("internet", r.COUNTRY_NAME_EN, group, r.COUNTRY_ID, value=r.INTERNET_USERS_VALUE, value2=r.MATHEMATICS)

names = {"GDP_PER_CAPITA_PPP": "GDP per capita", "INTERNET_USERS": "Internet users",
         "PUPIL_TEACHER_RATIO": "Pupil-teacher ratio", "PRIMARY_COMPLETION": "Primary completion",
         "EDUCATION_EXPENDITURE": "Education spending"}
for r in pd.read_csv(PISA / "PISA_WorldBank_Correlations.csv").itertuples():
    add("drivers", names[r.WORLD_BANK_INDICATOR], r.SUBJECT.title(), value=r.SPEARMAN_CORRELATION)

out = ROOT / "data"
out.mkdir(exist_ok=True)
table = pd.DataFrame(rows, columns=COLS)
table.to_excel(out / "dashboard_data.xlsx", sheet_name="data", index=False)
print(table.Panel.value_counts().to_string())
