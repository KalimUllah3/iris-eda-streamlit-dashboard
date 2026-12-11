# Iris EDA & Streamlit Dashboard

An interactive Exploratory Data Analysis (EDA) project using the classic Iris flower dataset.

## Dataset
- File: `iris_dataset.csv`
- 150 observations
- Numeric features: sepal length, sepal width, petal length, petal width
- Categorical feature: species
- Source: the classic Fisher Iris dataset, distributed with scikit-learn. Original dataset reference: UCI Machine Learning Repository, Iris Data Set.

## Data cleaning
The app performs these steps when it loads the data:
1. Checks missing values and duplicate rows.
2. Treats non-positive flower measurements as invalid.
3. Imputes numeric missing values with the median and categorical missing values with the mode.
4. Removes duplicate rows.
5. Detects outliers with the 1.5 × IQR rule and caps values at the IQR fences.

The standard Iris dataset is already tidy, so missing/invalid/duplicate counts may be zero. The dashboard displays the actual counts rather than inventing data issues.

## Visualizations
- Histogram
- Species count bar chart (count plot)
- Box plot
- Scatter plot
- Numeric correlation heatmap

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Create a **public** GitHub repository.
2. Upload `app.py`, `requirements.txt`, `iris_dataset.csv`, and `README.md`.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Select **Create app**, choose the repository and branch, and set the main file path to `app.py`.
5. Deploy. Open the generated public URL and test the filters, charts, and download button.

## Suggested GitHub repository description
Interactive Iris dataset EDA dashboard built with Python, Pandas, Plotly and Streamlit.

## LinkedIn post draft
I’m excited to share my **Iris Dataset EDA & Interactive Dashboard** project!

For this project, I explored the Iris dataset, performed data quality checks and preprocessing, handled missing values and duplicates, validated measurements, and detected/capped outliers using the IQR method.

I also built an interactive Streamlit dashboard featuring:
- Key dataset metrics and sidebar filters
- Histogram, species count chart, box plot and scatter plot
- Correlation heatmap
- Cleaned-data preview and CSV download

🔗 Live Dashboard: [PASTE YOUR STREAMLIT LIVE URL HERE]
💻 GitHub Repository: [PASTE YOUR PUBLIC GITHUB REPOSITORY URL HERE]

Thanks to **PSEB** and **Atomcamp** for the learning opportunity and support.

#Python #DataAnalytics #EDA #DataVisualization #Streamlit #DataScience #MachineLearning #PSEB #Atomcamp

Before posting, replace both placeholders with your real public links and tag the official PSEB and Atomcamp LinkedIn pages using LinkedIn's @mention suggestions.
