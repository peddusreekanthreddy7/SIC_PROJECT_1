# Dataset Directory

## File
- `heart_cleveland_numeric_categories.csv`: Preserved copy of the Cleveland Heart Disease dataset (`heart_cleveland_numeric_categories (2).csv`, 303 rows × 14 columns).

## Preservation Policy
The raw CSV file in `data/` must never be overwritten or modified in place. All cleaning, imputation, and feature engineering are performed in memory by `src/preprocessing.py`.

## Columns
| Column | Description | Type |
|---|---|---|
| `age` | Age in years | Numerical |
| `sex` | Sex (`0` = Female, `1` = Male) | Categorical |
| `cp` | Chest pain type (`1` = Typical angina, `2` = Atypical angina, `3` = Non-anginal pain, `4` = Asymptomatic) | Categorical |
| `trestbps` | Resting blood pressure (mm Hg) | Numerical |
| `chol` | Serum cholesterol (mg/dl) | Numerical |
| `fbs` | Fasting blood sugar > 120 mg/dl (`0` = False, `1` = True) | Categorical |
| `restecg` | Resting ECG results (`0` = Normal, `1` = ST-T abnormality, `2` = LV hypertrophy) | Categorical |
| `thalach` | Maximum heart rate achieved (bpm) | Numerical |
| `exang` | Exercise-induced angina (`0` = No, `1` = Yes) | Categorical |
| `oldpeak` | ST depression induced by exercise relative to rest | Numerical |
| `slope` | Slope of peak exercise ST segment (`1` = Upsloping, `2` = Flat, `3` = Downsloping) | Categorical |
| `ca` | Number of major vessels colored by fluoroscopy (`0`–`3`) | Categorical / Count |
| `thal` | Thalassemia (`3` = Normal, `6` = Fixed defect, `7` = Reversible defect) | Categorical |
| `target` | Heart disease diagnosis (`0` = No Disease, `1`–`4` = Disease severity) | Target |
