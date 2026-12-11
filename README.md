# Iris Dataset EDA & Interactive Streamlit Dashboard

An interactive Exploratory Data Analysis (EDA) project built using Python, Pandas, Plotly, and Streamlit. This project explores the classic Iris flower dataset, performs data quality checks, handles outliers, and presents key insights through an interactive web dashboard.

## 🚀 Live Project

- **Live Dashboard:** https://iris-eda-app-dashboard-kdpq7amcs54xmn3ujpxpnm.streamlit.app/
- **GitHub Repository:** https://github.com/KalimUllah3/iris-eda-streamlit-dashboard

## 📊 Project Overview

The objective of this project is to perform Exploratory Data Analysis on the Iris dataset and develop an interactive dashboard to explore the relationships and distributions of different flower measurements.

The dataset contains 150 observations, four numerical features, and one categorical feature representing three Iris species.

## 📁 Dataset Information

- **Dataset:** Iris Flower Dataset
- **File:** `iris_dataset.csv`
- **Total observations:** 150
- **Total columns:** 5
- **Numerical features:** 4
- **Categorical feature:** 1
- **Target category:** Species

### Dataset Features

| Feature | Description |
|---|---|
| sepal_length_cm | Sepal length in centimeters |
| sepal_width_cm | Sepal width in centimeters |
| petal_length_cm | Petal length in centimeters |
| petal_width_cm | Petal width in centimeters |
| species | Iris flower species |

**Species categories:** Setosa, Versicolor, and Virginica.

**Dataset Source:** Fisher's Iris dataset, distributed through Scikit-learn. Originally associated with the UCI Machine Learning Repository.

## 🧹 Data Cleaning & Preprocessing

The project includes the following data quality checks and preprocessing steps:

1. Checked missing values in all columns.
2. Identified duplicate records.
3. Checked for invalid non-positive flower measurements.
4. Handled missing numerical values using median imputation.
5. Handled missing categorical values using mode imputation.
6. Removed duplicate records.
7. Detected numerical outliers using the Interquartile Range (IQR) method.
8. Applied IQR-based capping to limit extreme values.

### Data Quality Results

| Data Quality Check | Result |
|---|---:|
| Original records | 150 |
| Missing values | 0 |
| Duplicate rows detected | 1 |
| Invalid non-positive measurements | 0 |
| Outliers in sepal length | 0 |
| Outliers in sepal width | 4 |
| Outliers in petal length | 0 |
| Outliers in petal width | 0 |

The dataset was cleaned and the processed data was saved as `iris_cleaned.csv`.

*Note: Outlier detection and capping are based on the 1.5 × IQR rule.*

## 📈 Exploratory Data Analysis & Visualizations

The project includes the following visualizations:

- **Histogram:** Understand the distribution of numerical features.
- **Bar Chart / Count Plot:** Compare the number of observations for each species.
- **Box Plot:** Examine the spread and potential outliers in numerical features.
- **Scatter Plot:** Explore relationships between two numerical features.
- **Correlation Heatmap:** Analyze correlations between numerical variables.

All visualizations include appropriate titles, labels, and readable axes.

## 🖥️ Interactive Streamlit Dashboard

The dashboard provides:

- Interactive sidebar filters for selecting Iris species.
- Key dataset metrics.
- Numerical feature distributions.
- Species count visualization.
- Box plots for comparing measurements.
- Scatter plots for exploring feature relationships.
- Correlation heatmap.
- Dataset preview.
- Download option for the processed dataset.

## 🛠️ Technologies Used

- **Python** – Programming language.
- **Pandas** – Data manipulation and analysis.
- **NumPy** – Numerical operations.
- **Plotly** – Interactive visualizations.
- **Matplotlib & Seaborn** – EDA visualizations.
- **Scikit-learn** – Iris dataset source.
- **Streamlit** – Interactive dashboard development.
- **GitHub** – Version control and project hosting.
- **Streamlit Community Cloud** – Dashboard deployment.

## 📂 Project Structure

```text
iris-eda-streamlit-dashboard/
│
├── app.py
├── eda.py
├── requirements.txt
├── iris_dataset.csv
├── iris_cleaned.csv
├── eda_visualizations.png
├── README.md
└── .gitignore
```

## ⚙️ Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/KalimUllah3/iris-eda-streamlit-dashboard.git
```

### 2. Open the project directory

```bash
cd iris-eda-streamlit-dashboard
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit dashboard

```bash
streamlit run app.py
```

The application will open in your browser.

### Run the EDA script

If you also want to run the separate EDA script, install its visualization dependencies if they are not already included:

```bash
pip install matplotlib seaborn
```

Then execute:

```bash
python eda.py
```

## ☁️ Deployment on Streamlit Community Cloud

The dashboard is deployed using Streamlit Community Cloud.

Deployment steps:

1. Push the project files to a public GitHub repository.
2. Visit https://share.streamlit.io/.
3. Sign in using your GitHub account.
4. Select **Create app**.
5. Choose the project repository.
6. Select the `main` branch.
7. Set the main file path to `app.py`.
8. Click **Deploy**.
9. Open the generated public URL and test the dashboard.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Exploratory Data Analysis (EDA).
- Data cleaning and preprocessing.
- Missing-value and duplicate detection.
- Outlier detection using the IQR method.
- Statistical analysis and data visualization.
- Interactive dashboard development using Streamlit.
- GitHub repository management.
- Deploying Python applications online.

## 👨‍💻 Author

**Kalim Ullah**
