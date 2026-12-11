import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Iris EDA Dashboard", page_icon="🌸", layout="wide")
st.title("🌸 Iris Dataset — EDA & Interactive Dashboard")
st.caption("Exploratory data analysis, data quality checks, IQR outlier treatment and interactive visualizations.")

DATA_PATH = Path(__file__).parent / "iris_dataset.csv"
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

raw = load_data()
df = raw.copy()
numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
categorical_cols = df.select_dtypes(exclude=np.number).columns.tolist()

# Data quality treatment
initial_rows = len(df)
missing_before = int(df.isna().sum().sum())
duplicates_before = int(df.duplicated().sum())

# Domain validation: flower measurements must be positive.
for col in numeric_cols:
    df.loc[df[col] <= 0, col] = np.nan

# Missing values: median for numeric, mode for categorical.
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())
for col in categorical_cols:
    if df[col].isna().any():
        mode = df[col].mode()
        df[col] = df[col].fillna(mode.iloc[0] if not mode.empty else "Unknown")

df = df.drop_duplicates().copy()
duplicates_removed = initial_rows - duplicates_before - len(df) if False else duplicates_before

# IQR treatment: cap outlying numeric observations at the IQR fences.
outlier_counts = {}
for col in numeric_cols:
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    mask = (df[col] < lower) | (df[col] > upper)
    outlier_counts[col] = int(mask.sum())
    df[col] = df[col].clip(lower, upper)

st.sidebar.header("Dashboard filters")
species_options = sorted(df["species"].dropna().unique().tolist())
selected_species = st.sidebar.multiselect("Flower species", species_options, default=species_options)
numeric_choice = st.sidebar.selectbox("Histogram / box plot feature", numeric_cols, index=2)
x_axis = st.sidebar.selectbox("Scatter X-axis", numeric_cols, index=0)
y_axis = st.sidebar.selectbox("Scatter Y-axis", numeric_cols, index=2)

filtered = df[df["species"].isin(selected_species)].copy()

st.subheader("Key metrics")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Records", f"{len(filtered):,}")
m2.metric("Species selected", len(selected_species))
m3.metric("Missing values after cleaning", int(filtered.isna().sum().sum()))
m4.metric("Duplicate rows removed", duplicates_before)

with st.expander("Data quality & cleaning summary"):
    quality = pd.DataFrame({
        "Check": ["Rows in original data", "Missing values before cleaning", "Duplicate rows detected",
                  "Invalid non-positive measurements", "Rows after duplicate removal"],
        "Result": [initial_rows, missing_before, duplicates_before,
                   int((raw[numeric_cols] <= 0).sum().sum()), len(df)]
    })
    st.dataframe(quality, use_container_width=True, hide_index=True)
    st.write("Outliers detected using the 1.5 × IQR rule (before capping):")
    st.dataframe(pd.DataFrame({"Feature": list(outlier_counts.keys()),
                               "Outliers detected": list(outlier_counts.values())}),
                 use_container_width=True, hide_index=True)
    st.info("Numeric missing values are imputed with the median; categorical missing values with the mode. "
            "Non-positive flower measurements are treated as invalid. Duplicate rows are removed. "
            "Numeric outliers are capped at the IQR fences. The standard Iris file has no missing or invalid "
            "measurements, so some cleaning counts may be zero.")

st.subheader("Visual exploration")
c1, c2 = st.columns(2)
with c1:
    fig = px.histogram(filtered, x=numeric_choice, color="species", marginal="rug",
                       title=f"Distribution of {numeric_choice.replace('_', ' ').title()}",
                       labels={numeric_choice: numeric_choice.replace("_", " ").title()},
                       barmode="overlay", opacity=0.65)
    st.plotly_chart(fig, use_container_width=True)
with c2:
    counts = filtered["species"].value_counts().rename_axis("species").reset_index(name="count")
    fig = px.bar(counts, x="species", y="count", color="species", text="count",
                 title="Flower count by species", labels={"species": "Species", "count": "Number of flowers"})
    st.plotly_chart(fig, use_container_width=True)

c3, c4 = st.columns(2)
with c3:
    fig = px.box(filtered, x="species", y=numeric_choice, color="species",
                 title=f"{numeric_choice.replace('_', ' ').title()} by species",
                 labels={"species": "Species", numeric_choice: numeric_choice.replace("_", " ").title()})
    st.plotly_chart(fig, use_container_width=True)
with c4:
    fig = px.scatter(filtered, x=x_axis, y=y_axis, color="species",
                     hover_data=["species"], title=f"{y_axis.replace('_', ' ').title()} vs {x_axis.replace('_', ' ').title()}",
                     labels={x_axis: x_axis.replace("_", " ").title(), y_axis: y_axis.replace("_", " ").title()})
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Correlation heatmap")
corr = filtered[numeric_cols].corr().round(2)
fig = px.imshow(corr, text_auto=True, aspect="auto", color_continuous_scale="RdBu_r",
                zmin=-1, zmax=1, title="Pearson correlation between numeric features")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Cleaned data preview")
st.dataframe(filtered, use_container_width=True, hide_index=True)
st.download_button("Download cleaned filtered data", filtered.to_csv(index=False).encode("utf-8"),
                   file_name="iris_cleaned_filtered.csv", mime="text/csv")
