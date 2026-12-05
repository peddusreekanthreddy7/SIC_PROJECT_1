# Phase 0 — Dataset Profile Report

- **Source File**: `heart_cleveland_numeric_categories (2).csv`
- **Dimensions**: 303 rows × 14 columns
- **Duplicate Rows**: 0
- **Total Missing Values**: 6 (across 6 distinct rows: `ca` has 4 missing, `thal` has 2 missing)

## 1. Column Schema & Data Types

| Column | Pandas Dtype | Missing | Unique / Range | Feature Role |
|---|---|---|---|---|
| `age` | `float64` | 0 | 29.0 – 77.0 | Numerical (Continuous) |
| `sex` | `float64` | 0 | {0.0, 1.0} | Categorical (Binary) |
| `cp` | `float64` | 0 | {1.0, 2.0, 3.0, 4.0} | Categorical (Nominal/Ordinal) |
| `trestbps` | `float64` | 0 | 94.0 – 200.0 | Numerical (Continuous) |
| `chol` | `float64` | 0 | 126.0 – 564.0 | Numerical (Continuous) |
| `fbs` | `float64` | 0 | {0.0, 1.0} | Categorical (Binary) |
| `restecg` | `float64` | 0 | {0.0, 1.0, 2.0} | Categorical (Nominal) |
| `thalach` | `float64` | 0 | 71.0 – 202.0 | Numerical (Continuous) |
| `exang` | `float64` | 0 | {0.0, 1.0} | Categorical (Binary) |
| `oldpeak` | `float64` | 0 | 0.0 – 6.2 | Numerical (Continuous) |
| `slope` | `float64` | 0 | {1.0, 2.0, 3.0} | Categorical (Ordinal) |
| `ca` | `float64` | 4 | {0.0, 1.0, 2.0, 3.0} | Categorical / Count (0–3 vessels) |
| `thal` | `float64` | 2 | {3.0, 6.0, 7.0} | Categorical (Nominal) |
| `target` | `int64` | 0 | {0, 1, 2, 3, 4} | Target (0 = No Disease, 1–4 = Disease severity) |

## 2. Numerical Features Summary (Raw, N = 303)

| Feature | Mean | Std | Min | 25% | 50% (Median) | 75% | Max | IQR Outliers |
|---|---|---|---|---|---|---|---|---|
| `age` | 54.44 | 9.04 | 29.0 | 48.0 | 56.0 | 61.0 | 77.0 | 0 |
| `trestbps` | 131.69 | 17.60 | 94.0 | 120.0 | 130.0 | 140.0 | 200.0 | 9 |
| `chol` | 246.69 | 51.78 | 126.0 | 211.0 | 241.0 | 275.0 | 564.0 | 5 |
| `thalach` | 149.61 | 22.88 | 71.0 | 133.5 | 153.0 | 166.0 | 202.0 | 1 |
| `oldpeak` | 1.04 | 1.16 | 0.0 | 0.0 | 0.8 | 1.6 | 6.2 | 5 |

## 3. Target Distribution

| `target` Value | Count | Percentage | Binary Mapping |
|---|---|---|---|
| `0` | 164 | 54.13% | No Disease (0) — 164 (54.13%) |
| `1` | 55 | 18.15% | Disease (1) — 139 (45.87%) |
| `2` | 36 | 11.88% | Disease (1) |
| `3` | 35 | 11.55% | Disease (1) |
| `4` | 13 | 4.29% | Disease (1) |

## 4. Categorical Feature Distributions

- **`sex`**: `1.0` (Male) = 206 (67.99%), `0.0` (Female) = 97 (32.01%)
- **`cp`**: `1.0` = 23, `2.0` = 50, `3.0` = 86, `4.0` = 144
- **`fbs`**: `0.0` = 258, `1.0` = 45
- **`restecg`**: `0.0` = 151, `1.0` = 4, `2.0` = 148
- **`exang`**: `0.0` = 204, `1.0` = 99
- **`slope`**: `1.0` = 142, `2.0` = 140, `3.0` = 21
- **`ca`**: `0.0` = 176, `1.0` = 65, `2.0` = 38, `3.0` = 20, `NaN` = 4
- **`thal`**: `3.0` = 166, `6.0` = 18, `7.0` = 117, `NaN` = 2

## 5. Missing Value Rows

The 6 missing values occur in 6 separate rows (indices 87, 166, 192, 266, 287, 302). No row has more than one missing value. Mode imputation fills `ca` with `0.0` and `thal` with `3.0`.
