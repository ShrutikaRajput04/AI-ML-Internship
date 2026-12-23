from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "employee_attrition_sample.csv")
print(df.head(10))
print("\nSummary:\n", df.describe(include="all"))
print("\nMissing values:\n", df.isna().sum())
print("\nAttrition distribution (%):\n", df["Attrition"].value_counts(normalize=True).mul(100).round(1))
print("\nTask 1 scope: initial EDA only; no prediction model is trained.")
