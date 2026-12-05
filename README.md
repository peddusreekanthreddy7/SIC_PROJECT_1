# HeartScope — Heart Disease Data Analytics Platform

**Turning Cardiovascular Data into Meaningful Insights**

An interactive cardiovascular health data analytics platform built using **Python, Pandas, NumPy, SciPy, Matplotlib, and Streamlit**, featuring reproducible data cleaning, exploratory data analysis, descriptive and inferential statistics, automated insights, and interactive patient exploration.

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Problem Statement](#problem-statement)
3. [Project Objectives](#project-objectives)
4. [Features](#features)
5. [Dataset Description & Data Dictionary](#dataset-description--data-dictionary)
6. [Architecture](#architecture)
7. [Methodology](#methodology)
8. [Key Findings](#key-findings)
9. [Installation & Execution](#installation--execution)
10. [Repository Structure](#repository-structure)
11. [Testing](#testing)
12. [Team Members & Contributions](#team-members--contributions)
13. [Limitations & Future Scope](#limitations--future-scope)
14. [Disclaimer](#disclaimer)

---

## Project Overview

**HeartScope** transforms the Cleveland Heart Disease dataset (`303` patient records, `14` clinical and demographic attributes) into an end-to-end, reproducible analytics platform. It demonstrates practical application of data processing, data quality engineering, descriptive and inferential statistics, data visualization, and interactive Streamlit dashboard design.

---

## Problem Statement

Clinical cardiovascular datasets often contain missing values, mixed numerical and categorical encodings, and subtle statistical patterns that are difficult to interpret from raw tabular records alone. Analysts and students need a structured, transparent workflow to validate data quality, test statistical hypotheses, and explore patient subgroups without conflating correlation with causation.

---

## Project Objectives

1. Build a reproducible preprocessing pipeline that preserves the raw dataset and original target categories (`0–4`).
2. Perform comprehensive Exploratory Data Analysis (EDA) across demographic, clinical, and exercise-test variables.
3. Apply descriptive statistics (mean, median, mode, range, variance, std, quartiles, IQR) and inferential tests (Shapiro–Wilk, Mann–Whitney U, Welch's t-test, Chi-square, Cramér's V).
4. Generate dynamic, data-backed findings without hardcoded assumptions.
5. Deliver a clean, multi-page Streamlit dashboard for interactive exploration and CSV export.

---

## Features

- **Overview**: Executive KPIs, target distribution charts, dynamic key findings cards, and raw data preview.
- **Data Quality**: Before/after cleaning comparison, missing-value visualization (`ca`: 4, `thal`: 2), schema validation, 1.5 × IQR outlier analysis (`19` rows preserved), and cleaned CSV download.
- **Exploratory Analysis**: 14+ annotated Matplotlib visualizations covering numerical distributions, categorical breakdowns, disease comparisons, scatter relationships, independent-scale boxplots, and correlation heatmap.
- **Statistical Insights**: Full descriptive table, disease vs no-disease comparison, numerical correlation & covariance matrices, hypothesis tests with effect sizes, and interactive grouped analysis.
- **Patient Explorer**: Multi-filter sidebar (age range, gender, disease status, target severity `0–4`), empty-state handling, filtered charts, summary statistics, and CSV export.

---

## Dataset Description & Data Dictionary

- **File**: `data/heart_cleveland_numeric_categories.csv` (`303` rows × `14` columns)
- **Target**: `0` = No Disease (`164` records, `54.1%`), `1–4` = Disease severity (`139` records, `45.9%`)

| Column | Description | Type |
|---|---|---|
| `age` | Age in years (`29`–`77`) | Numerical |
| `sex` | Sex (`0` = Female, `1` = Male) | Categorical |
| `cp` | Chest pain type (`1`–`4`) | Categorical |
| `trestbps` | Resting blood pressure (mm Hg) | Numerical |
| `chol` | Serum cholesterol (mg/dl) | Numerical |
| `fbs` | Fasting blood sugar > 120 mg/dl (`0`/`1`) | Categorical |
| `restecg` | Resting ECG results (`0`–`2`) | Categorical |
| `thalach` | Maximum heart rate achieved (bpm) | Numerical |
| `exang` | Exercise-induced angina (`0` = No, `1` = Yes) | Categorical |
| `oldpeak` | ST depression induced by exercise | Numerical |
| `slope` | Slope of peak exercise ST segment (`1`–`3`) | Categorical |
| `ca` | Major vessels colored by fluoroscopy (`0`–`3`) | Categorical |
| `thal` | Thalassemia (`3` = Normal, `6` = Fixed, `7` = Reversible) | Categorical |
| `target` | Diagnosis severity (`0` = No Disease, `1`–`4` = Disease) | Target |

---

## Architecture

```mermaid
flowchart LR
    A["Raw CSV (303 x 14)"] --> B["src/preprocessing.py"]
    B --> C["src/statistics.py"]
    B --> D["src/visualizations.py"]
    C --> E["src/insights.py"]
    B --> F["app.py (Streamlit Dashboard)"]
    C --> F
    D --> F
    E --> F
```

- **Technology Stack**: Python 3.15, Pandas, NumPy, SciPy, Matplotlib, Streamlit, Pytest, `python-pptx`.

---

## Methodology

1. **Data Preprocessing (`src/preprocessing.py`)**: Preserves raw CSV; checks duplicates (`0` found); imputes discrete missing values by mode (`ca` → `0`, `thal` → `3`); validates domains and physiological bounds; detects IQR outliers (`19` rows) and preserves them as valid clinical readings; creates `target_binary` without overwriting `target` (`0–4`).
2. **EDA (`src/visualizations.py`, `notebooks/heart_disease_eda.ipynb`)**: Generates 14 labeled charts exported to `reports/figures/`.
3. **Statistical Analysis (`src/statistics.py`)**: Computes descriptive metrics, group comparisons, Pearson correlation and covariance for numerical features, Shapiro–Wilk normality checks, Mann–Whitney U / Welch's t-tests, and Chi-square tests with Cramér's V.

---

## Key Findings

- **Disease Prevalence**: `45.9%` (`139/303`) of records indicate heart disease (`target` 1–4).
- **Age Pattern**: Disease rate peaks in the `60-69` age bracket (`60.5%`); mean age is `56.6` vs `52.6` years (`p = 3.92e-05`).
- **Gender**: Male records (`68.0%` of cohort) show a `55.3%` disease rate vs `25.8%` for females ($\chi^2$ `p = 2.67e-06`, Cramér's V = `0.270`).
- **Maximum Heart Rate (`thalach`)**: Disease patients average `139.3` bpm vs `158.4` bpm (`p = 1.86e-13`); `age` and `thalach` correlate negatively (`r = -0.394`).
- **ST Depression & Chest Pain**: `oldpeak` averages `1.57` vs `0.59` (`p = 6.81e-13`); Asymptomatic chest pain (`cp = 4`, `n = 144`) has a `72.9%` disease rate. Strongest categorical associations: `thal` (V = `0.522`) and `cp` (V = `0.520`).

---

## Installation & Execution

```bash
# 1. Clone the repository
git clone https://github.com/peddusreekanthreddy7/SIC_PROJECT_1.git
cd SIC_PROJECT_1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the Streamlit dashboard
streamlit run app.py
```

---

## Repository Structure

```text
SIC_PROJECT_1/
├── app.py
├── data/
│   ├── README.md
│   └── heart_cleveland_numeric_categories.csv
├── notebooks/
│   └── heart_disease_eda.ipynb
├── presentation/
│   ├── HeartScope.pptx
│   └── HeartScope.pdf
├── reports/
│   ├── figures/
│   ├── project_audit.md
│   ├── dataset_profile.md
│   ├── technical_debt.md
│   ├── data_quality_report.md
│   ├── eda_findings.md
│   ├── statistical_analysis.md
│   ├── key_findings.md
│   └── testing_report.md
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── statistics.py
│   ├── visualizations.py
│   └── insights.py
├── tests/
│   ├── test_preprocessing.py
│   └── test_statistics.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## Testing

Run the automated test suite:

```bash
pytest -v
```

---

## Team Members & Contributions

**Team `status_200`** — IIITDM Kurnool | Samsung Innovation Campus (Data Science Case Study)

| Team Member | Roll No. | GitHub Handle | Role / Area |
|---|---|---|---|
| Peddu Sreekanth Reddy | `124me0020` | `@peddusreekanthreddy7` | Architecture, Streamlit Dashboard (`app.py`), GitHub Integration |
| Bakki Tejaswini | `125ad0055` | `@Tejaswinibakki` | Data Preprocessing (`src/preprocessing.py`), Visualizations (`src/visualizations.py`) |
| Khushi | `125AD0029` | `@khushi-gitx19` | Statistical Analysis (`src/statistics.py`), Insights (`src/insights.py`), Reports |

---

## Limitations & Future Scope

- **Limitations**: Small cross-sectional cohort (`N = 303`), male over-representation (`68.0%`), and observational design (correlation does not imply causation).
- **Future Scope**: Controlled predictive modeling (Logistic Regression, Decision Tree, Random Forest with stratified cross-validation and strict train/test isolation) and multi-cohort external validation.

---

## Disclaimer

This project is developed strictly for academic and educational data analytics purposes. It does **not** provide medical advice, clinical diagnosis, or treatment recommendations.
