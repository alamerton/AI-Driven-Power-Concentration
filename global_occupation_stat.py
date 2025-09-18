# %%
"""
Data source: ILOSTAT employment by sex, age, and occupation (thousands)
URL: https://rshiny.ilo.org/dataexplorer56/?lang=en&segment=indicator&id=EMP_TEMP_SEX_AGE_OCU_NB_A
"""

import pandas as pd

# Load CSV
df = pd.read_csv("data/employment_data.csv")

# Filter relevant columns and rows
# Keep only total sex and working-age population (15+ or 15-64)
df_filtered = df[
    (df["sex.label"] == "Total")
    & (df["classif1.label"].str.contains("Age"))
    & (df["classif2.label"] != "Total")  # exclude total to get breakdown
]

# Group by occupation skill level and sum obs_value across countries
occupation_global = df_filtered.groupby("classif2.label")["obs_value"].sum()

# Compute global total
global_total = occupation_global.sum()

# Compute percentages
occupation_percent = (occupation_global / global_total) * 100

# Output as DataFrame
result = occupation_percent.reset_index()
result.columns = ["Occupation Skill Level", "Global Employment Share (%)"]

# Save to CSV
result.to_csv("global_occupation_proportions.csv", index=False)

print(result)

# %%
