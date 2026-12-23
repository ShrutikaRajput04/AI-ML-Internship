from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "iris.csv")
print(df.head(10))
print("\nDescriptive statistics:\n", df.describe())
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate records:", df.duplicated().sum())
print("\nSpecies counts:\n", df["species"].value_counts())
