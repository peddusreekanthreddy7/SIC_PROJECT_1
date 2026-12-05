# Phase 2 — Exploratory Data Analysis Findings

All findings below are computed directly from the cleaned Cleveland Heart Disease dataset (`N = 303`, `0` duplicates, `0` missing values after mode imputation of `ca` and `thal`). Exported figures are stored in `reports/figures/`.

## 1. Target & Demographic Overview
- **Disease Prevalence** (`03_disease_status_distribution.png`, `04_target_categories.png`):
  - `No Disease` (`target = 0`): `164` patients (`54.13%`).
  - `Disease` (`target = 1–4`): `139` patients (`45.87%`), distributed across severity `1` (`55`), `2` (`36`), `3` (`35`), and `4` (`13`).
- **Age Distribution** (`01_age_distribution.png`):
  - Patient ages range from `29` to `77` years (mean `54.4`, median `56.0`, std `9.04`). Most patients fall in the `50-59` (`125`) and `60-69` (`81`) brackets.
- **Gender Distribution** (`02_gender_distribution.png`):
  - Males account for `206` records (`67.99%`) and females for `97` records (`32.01%`), indicating a ~2.1:1 male-to-female ratio in the dataset.

## 2. Age Group vs Heart Disease (`05_age_group_vs_disease.png`)
- Disease proportion rises steadily through middle and older adulthood:
  - `Below 30` (n = 1): `0.00%` disease
  - `30-39` (n = 14): `28.57%` disease (`4` / `14`)
  - `40-49` (n = 72): `30.56%` disease (`22` / `72`)
  - `50-59` (n = 125): `48.00%` disease (`60` / `125`)
  - `60-69` (n = 81): `60.49%` disease (`49` / `81`)
  - `70+` (n = 10): `40.00%` disease (`4` / `10`, small subgroup)
- **Limitation**: Small sample sizes at the extremes (`Below 30` and `70+`) limit generalizability for those age bands.

## 3. Gender vs Heart Disease (`10_gender_vs_disease.png`)
- **Male**: `114` of `206` (`55.34%`) have heart disease.
- **Female**: `25` of `97` (`25.77%`) have heart disease.
- **Interpretation**: Male records in this cohort show more than double the observed disease rate of female records, though selection bias in clinical referral cohorts may contribute.

## 4. Chest Pain Categories (`09_chest_pain_distribution.png`)
- `Asymptomatic` (`cp = 4`) is the largest category (`144` patients, `47.52%`), and `72.92%` (`105` / `144`) of asymptomatic patients in this dataset have heart disease.
- By contrast, `Atypical Angina` (`cp = 2`, `18.00%` disease), `Non-Anginal Pain` (`cp = 3`, `20.93%` disease), and `Typical Angina` (`cp = 1`, `30.43%` disease) have substantially lower observed disease rates.

## 5. Clinical Numerical Distributions & Group Comparisons
- **Resting Blood Pressure (`trestbps`)** (`07_trestbps_distribution.png`): Mean `131.69` mm Hg, median `130.0`. Disease mean `134.57` vs No Disease mean `129.25` (both medians `130.0`).
- **Serum Cholesterol (`chol`)** (`06_cholesterol_distribution.png`): Mean `246.69` mg/dl, median `241.0`. Disease mean `251.47` (median `249.0`) vs No Disease mean `242.64` (median `234.5`).
- **Maximum Heart Rate (`thalach`)** (`08_thalach_distribution.png`): Mean `149.61` bpm, median `153.0`. Disease patients average `139.26` bpm (median `142.0`) compared to `158.38` bpm (median `161.0`) for No Disease patients.
- **ST Depression (`oldpeak`)**: Disease mean `1.57` (median `1.4`) vs No Disease mean `0.59` (median `0.2`).
- **Boxplots (`13_numeric_boxplots.png`)**: Independent-scale boxplots confirm right-skewness in `chol` and `oldpeak` and preserve `19` patient rows containing IQR outliers.

## 6. Bivariate Relationships & Correlations
- **Age vs Maximum Heart Rate (`11_age_vs_thalach.png`)**: Moderate negative correlation (`r = -0.3938`); older patients tend to achieve lower maximum heart rates, and disease records cluster toward lower `thalach`.
- **Cholesterol vs Age (`12_chol_vs_age.png`)**: Weak positive correlation (`r = 0.2090`).
- **Correlation Heatmap (`14_correlation_heatmap.png`)**: Among continuous features, `oldpeak` (`r = 0.4245`) and `thalach` (`r = -0.4172`) show the strongest linear associations with `target_binary`, followed by `age` (`r = 0.2231`), `trestbps` (`r = 0.1508`), and `chol` (`r = 0.0852`).

## 7. Key Limitations
1. **Cross-sectional observational data**: Correlations and group differences do not establish causation.
2. **Sample size & demographics**: `303` records from a single historical clinical cohort (`67.99%` male) may not represent broader populations.
3. **Educational scope**: Patterns observed here are for statistical learning, not clinical diagnosis.
