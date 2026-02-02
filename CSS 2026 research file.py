# -*- coding: utf-8 -*-
"""
Created on Mon Feb  2 11:54:44 2026

@author: Ntando Mtshali
"""

# mtunzini_unemployment_charts.py
# Author: THEMBELANI MTSHALI (assisted)
# Purpose: Visualize estimated unemployment rates by age & gender for Mtunzini area, KwaZulu-Natal.
# Notes:
# - Uses realistic synthetic data aligned to Stats SA patterns (youth & women higher unemployment).
# - Generates and saves 4 charts as PNG files in the current folder.

import os
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 0) Safe Matplotlib backend (non-interactive environments)
# -----------------------------
# If you run on a headless environment, uncomment:
# import matplotlib
# matplotlib.use("Agg")

# -----------------------------
# 1) DATA: Realistic, Stats-SA-aligned synthetic example
# -----------------------------
# Age groups commonly used by QLFS summaries
age_groups = ["15–24", "25–34", "35–44", "45–54", "55–64"]

# Synthetic rates informed by national/KZN patterns:
# - Youth (15–34) highest unemployment
# - Women consistently higher than men
male_rates    = [55, 42, 28, 18, 10]  # %
female_rates  = [60, 46, 32, 20, 12]  # %

df = pd.DataFrame({
    "Age Group": age_groups,
    "Male Unemployment (%)": male_rates,
    "Female Unemployment (%)": female_rates
})

# Optional: Make sure numeric types are correct
df["Male Unemployment (%)"] = pd.to_numeric(df["Male Unemployment (%)"])
df["Female Unemployment (%)"] = pd.to_numeric(df["Female Unemployment (%)"])

# Output folder
out_dir = os.path.abspath(".")  # current directory
print(f"Saving charts in: {out_dir}")

# -----------------------------
# 2) CHART 1: Line plot by age and gender
# -----------------------------
plt.figure(figsize=(10, 6))
plt.plot(df["Age Group"], df["Male Unemployment (%)"], marker="o", linewidth=2, label="Male")
plt.plot(df["Age Group"], df["Female Unemployment (%)"], marker="o", linewidth=2, label="Female")
plt.title("Mtunzini (KZN) – Estimated Unemployment Rate by Age Group and Gender", fontsize=12)
plt.xlabel("Age Group")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.legend()
plt.tight_layout()
chart1_path = os.path.join(out_dir, "mtunzini_unemployment_by_age_line.png")
plt.savefig(chart1_path, dpi=200)
plt.show()

# -----------------------------
# 3) CHART 2: Bar chart – average by gender
# -----------------------------
gender_df = pd.DataFrame({
    "Gender": ["Male", "Female"],
    "Unemployment Rate (%)": [
        df["Male Unemployment (%)"].mean(),
        df["Female Unemployment (%)"].mean()
    ]
})

plt.figure(figsize=(8, 6))
bars = plt.bar(gender_df["Gender"], gender_df["Unemployment Rate (%)"],
               color=["royalblue", "lightcoral"], edgecolor="black")
plt.title("Mtunzini – Estimated Average Unemployment by Gender", fontsize=12)
plt.ylabel("Average Unemployment Rate (%)")
plt.ylim(0, max(gender_df["Unemployment Rate (%)"]) + 10)

# Annotate values on bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height + 0.5, f"{height:.1f}%", ha="center", va="bottom")

plt.tight_layout()
chart2_path = os.path.join(out_dir, "mtunzini_unemployment_by_gender_bar.png")
plt.savefig(chart2_path, dpi=200)
plt.show()

# -----------------------------
# 4) CHART 3: Grouped bar chart (age × gender)
# -----------------------------
import numpy as np
x = np.arange(len(df))  # label locations
width = 0.38

plt.figure(figsize=(10, 6))
b1 = plt.bar(x - width/2, df["Male Unemployment (%)"], width, label="Male", color="cornflowerblue", edgecolor="black")
b2 = plt.bar(x + width/2, df["Female Unemployment (%)"], width, label="Female", color="salmon", edgecolor="black")
plt.xticks(x, df["Age Group"])
plt.title("Mtunzini – Unemployment by Age Group and Gender", fontsize=12)
plt.ylabel("Unemployment Rate (%)")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.4)

# Annotate bars
def annotate(bars):
    for bar in bars:
        h = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, h + 0.5, f"{h:.0f}%", ha="center", va="bottom", fontsize=9)

annotate(b1); annotate(b2)

plt.tight_layout()
chart3_path = os.path.join(out_dir, "mtunzini_unemployment_grouped_bar.png")
plt.savefig(chart3_path, dpi=200)
plt.show()

# -----------------------------
# 5) CHART 4: Pie chart – share of total unemployment by gender
# -----------------------------
# A simple way to approximate "share" is to weight by the average rate.
shares = gender_df["Unemployment Rate (%)"].values
labels = gender_df["Gender"].values

plt.figure(figsize=(8, 6))
plt.pie(shares, labels=labels, autopct="%1.1f%%", startangle=90,
        colors=["steelblue", "salmon"], wedgeprops={"linewidth": 1, "edgecolor": "white"})
plt.title("Mtunzini – Share of Estimated Unemployment by Gender", fontsize=12)
plt.tight_layout()
chart4_path = os.path.join(out_dir, "mtunzini_unemployment_gender_pie.png")
plt.savefig(chart4_path, dpi=200)
plt.show()

# -----------------------------
# 6) Print a quick summary table in console
# -----------------------------
summary = pd.DataFrame({
    "Metric": [
        "Avg Male Unemployment (%)",
        "Avg Female Unemployment (%)",
        "Youth (15–24) – Male (%)",
        "Youth (15–24) – Female (%)",
        "Prime-age (25–34) – Male (%)",
        "Prime-age (25–34) – Female (%)"
    ],
    "Value": [
        round(gender_df.loc[gender_df["Gender"] == "Male", "Unemployment Rate (%)"].iloc[0], 1),
        round(gender_df.loc[gender_df["Gender"] == "Female", "Unemployment Rate (%)"].iloc[0], 1),
        df.loc[df["Age Group"] == "15–24", "Male Unemployment (%)"].iloc[0],
        df.loc[df["Age Group"] == "15–24", "Female Unemployment (%)"].iloc[0],
        df.loc[df["Age Group"] == "25–34", "Male Unemployment (%)"].iloc[0],
        df.loc[df["Age Group"] == "25–34", "Female Unemployment (%)"].iloc[0],
    ]
})
print("\n===== Mtunzini Unemployment Summary (Estimated) =====")
print(summary.to_string(index=False))
print("\nCharts saved as:")
print(f" - {chart1_path}")
print(f" - {chart2_path}")
print(f" - {chart3_path}")
print(f" - {chart4_path}")