from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "student_performance.csv")
print("First 10 rows:\n", df.head(10))
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate records:", df.duplicated().sum())
df = df.drop_duplicates().copy()
df["Science_Score"] = df["Science_Score"].fillna(df["Science_Score"].median())
df.to_csv(ROOT / "data" / "student_performance_cleaned.csv", index=False)
scores = ["Math_Score", "Science_Score", "English_Score"]
print("\nDescriptive statistics:\n", df[scores].describe())
print("\nMean:\n", df[scores].mean())
print("\nMedian:\n", df[scores].median())
print("\nMode:\n", df[scores].mode().iloc[0])
for column in scores:
    fig, ax = plt.subplots()
    ax.hist(df[column], bins=12, edgecolor="black")
    ax.set(title=f"{column} Distribution", xlabel=column, ylabel="Students")
    fig.tight_layout()
    fig.savefig(ROOT / "images" / f"{column.lower()}_histogram.png", dpi=140)
    plt.close(fig)
print("Cleaned dataset saved.")
