from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).parent
df = pd.read_csv(ROOT / "iris_dataset.csv")
print("HEAD\n", df.head(), "\n")
print("DESCRIBE\n", df.describe(include="all"), "\n")
print("INFO")
df.info()
print("\nMissing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

num = df.select_dtypes(include=np.number).columns.tolist()
cat = df.select_dtypes(exclude=np.number).columns.tolist()
invalid_count = int((df[num] <= 0).sum().sum())
print("Invalid non-positive measurements:", invalid_count)

# Cleaning
for c in num:
    df.loc[df[c] <= 0, c] = np.nan
    df[c] = df[c].fillna(df[c].median())
for c in cat:
    if df[c].isna().any():
        df[c] = df[c].fillna(df[c].mode().iloc[0])
df = df.drop_duplicates()

outlier_report = {}
for c in num:
    q1, q3 = df[c].quantile([.25, .75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    outlier_report[c] = int(((df[c] < lo) | (df[c] > hi)).sum())
    df[c] = df[c].clip(lo, hi)

print("\nIQR outliers detected before capping:\n", outlier_report)
df.to_csv(ROOT / "iris_cleaned.csv", index=False)

sns.set_theme()
fig, axes = plt.subplots(2, 3, figsize=(16, 10))
sns.histplot(data=df, x=num[0], hue="species", kde=True, ax=axes[0, 0])
axes[0, 0].set_title("Histogram: Sepal Length (cm)")
sns.countplot(data=df, x="species", hue="species", palette="deep", legend=False, ax=axes[0, 1])
axes[0, 1].set_title("Count Plot: Species")
sns.boxplot(data=df, x="species", y=num[2], ax=axes[0, 2])
axes[0, 2].set_title("Box Plot: Petal Length by Species")
sns.scatterplot(data=df, x=num[0], y=num[2], hue="species", ax=axes[1, 0])
axes[1, 0].set_title("Scatter Plot: Sepal vs Petal Length")
sns.heatmap(df[num].corr(), annot=True, cmap="coolwarm", center=0, ax=axes[1, 1])
axes[1, 1].set_title("Correlation Heatmap")
axes[1, 2].axis("off")
fig.tight_layout()
fig.savefig(ROOT / "eda_visualizations.png", dpi=160, bbox_inches="tight")
print("\nSaved iris_cleaned.csv and eda_visualizations.png")
