"""Correlate PISA 2025 proficiency with World Bank indicators observed in 2022 or earlier.

Run from the repository root:  python analysis/lagged_correlations.py
Needs: pandas, scipy
"""
from pathlib import Path
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
PISA = ROOT / "Global_Analysis" / "PISA_2025"
CUTOFF = 2022  # at least three years before PISA 2025

scores = pd.read_csv(PISA / "PISA_WorldBank_Combined.csv")[["MATCH_KEY", "MATHEMATICS", "READING"]]
raw = pd.read_csv(PISA / "WorldBank_Raw_Observations.csv").dropna(subset=["VALUE"])
latest = raw[raw["YEAR"] <= CUTOFF].sort_values("YEAR").groupby(["INDICATOR", "MATCH_KEY"]).tail(1)

rows = []
for indicator, values in latest.groupby("INDICATOR"):
    data = scores.merge(values[["MATCH_KEY", "VALUE", "YEAR"]], on="MATCH_KEY")
    for subject in ("MATHEMATICS", "READING"):
        rho, p = spearmanr(data[subject], data["VALUE"])
        rows.append([subject, indicator, round(rho, 3), p, len(data), data["YEAR"].min(), data["YEAR"].max()])

result = pd.DataFrame(rows, columns=["SUBJECT", "WORLD_BANK_INDICATOR", "LAGGED_SPEARMAN_CORRELATION",
                                     "P_VALUE", "SAMPLE_SIZE", "EARLIEST_YEAR", "LATEST_YEAR"])
# Benjamini-Hochberg adjustment across all tests
ranked = result["P_VALUE"].sort_values()
adjusted = (ranked * len(ranked) / range(1, len(ranked) + 1))[::-1].cummin()[::-1].clip(upper=1)
result["FDR_ADJUSTED_P_VALUE"] = adjusted

out = PISA / "Statistical_Validation" / "02_Lagged_Correlation_Validation.csv"
result.to_csv(out, index=False)
print(result.to_string(index=False))
