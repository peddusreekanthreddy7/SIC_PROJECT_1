# Phase 1 — Data Quality Report

## 1. Before-and-After Summary

| Metric | Raw Dataset | Cleaned Dataset |
|---|---|---|
| Dimensions (Rows × Columns) | 303 × 14 | 303 × 22 (14 original + 8 derived) |
| Total Missing Values | 6 (`ca`: 4, `thal`: 2) | 0 |
| Duplicate Rows | 0 | 0 |
| Schema & Value Validation | Valid | Valid |
| Original `target` Categories (`0–4`) | Preserved | Preserved |

## 2. Missing Values & Imputation Decisions

- **Missingness**:
  - `ca` (number of major vessels): `4` missing values (`1.32%`), imputed with column mode `0`.
  - `thal` (thalassemia): `2` missing values (`0.66%`), imputed with column mode `3`.
  - All other 12 columns have `0` missing values.
- **Rationale**: Missingness is limited to 6 discrete categorical observations (`1.98%` of rows). Mode imputation preserves all 303 patient records without distorting sample size or introducing non-existent category codes.

## 3. Duplicate & Schema Validation

- **Duplicate Check**: `0` exact duplicate rows detected.
- **Categorical Domain Validation**: All non-null values in `sex`, `cp`, `fbs`, `restecg`, `exang`, `slope`, `ca`, `thal`, and `target` fall within their documented clinical code sets.
- **Physiological Bounds Validation**: `0` impossible values detected (`age` in `[29, 77]`, `trestbps` in `[94, 200]`, `chol` in `[126, 564]`, `thalach` in `[71, 202]`, `oldpeak` in `[0.0, 6.2]`).

## 4. Outlier Analysis (1.5 × IQR Method)

Outliers were detected across 5 continuous numerical features (`19` distinct patient rows contain at least one outlier reading):

| Feature | Q1 | Q3 | IQR | Lower Bound | Upper Bound | Outliers | Outlier % |
|---|---:|---:|---:|---:|---:|---:|---:|
| `age` | 48.0 | 61.0 | 13.0 | 28.50 | 80.50 | 0 | 0.00% |
| `trestbps` | 120.0 | 140.0 | 20.0 | 90.00 | 170.00 | 9 | 2.97% |
| `chol` | 211.0 | 275.0 | 64.0 | 115.00 | 371.00 | 5 | 1.65% |
| `thalach` | 133.5 | 166.0 | 32.5 | 84.75 | 214.75 | 1 | 0.33% |
| `oldpeak` | 0.0 | 1.6 | 1.6 | -2.40 | 4.00 | 5 | 1.65% |

- **Decision**: All outlier observations are **preserved** because they represent plausible clinical extremes (e.g., severe hypertension `trestbps` up to `200` mm Hg or hypercholesterolemia `chol` up to `564` mg/dl) rather than data entry errors.

## 5. Feature Engineering (Derived Columns)

- `target_binary`: `0` (No Disease, `target == 0`, n = 164) vs `1` (Disease, `target > 0`, n = 139). Original `target` (`0–4`) is preserved intact.
- `status`: `"No Disease"` / `"Disease"`.
- `sex_name`, `cp_label`, `restecg_label`, `slope_label`, `thal_label`: Human-readable category labels.
- `age_group`: Bins `[0, 29, 39, 49, 59, 69, 120]` labeled `["Below 30", "30-39", "40-49", "50-59", "60-69", "70+"]`.
