# Phase 3 — Statistical Analysis Report

All calculations are generated reproducibly by `src/statistics.py` on the cleaned Cleveland Heart Disease dataset (`N = 303`, `No Disease = 164`, `Disease = 139`).

## 1. Descriptive Statistics (Numerical Features)

| Feature | Count | Mean | Median | Mode | Min | Max | Range | Variance | Std Dev | Q1 | Q3 | IQR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `age` | 303 | 54.44 | 56.0 | 58.0 | 29.0 | 77.0 | 48.0 | 81.70 | 9.04 | 48.0 | 61.0 | 13.0 |
| `trestbps` | 303 | 131.69 | 130.0 | 120.0 | 94.0 | 200.0 | 106.0 | 309.75 | 17.60 | 120.0 | 140.0 | 20.0 |
| `chol` | 303 | 246.69 | 241.0 | 197.0 | 126.0 | 564.0 | 438.0 | 2680.85 | 51.78 | 211.0 | 275.0 | 64.0 |
| `thalach` | 303 | 149.61 | 153.0 | 162.0 | 71.0 | 202.0 | 131.0 | 523.27 | 22.88 | 133.5 | 166.0 | 32.5 |
| `oldpeak` | 303 | 1.04 | 0.8 | 0.0 | 0.0 | 6.2 | 6.2 | 1.35 | 1.16 | 0.0 | 1.6 | 1.6 |

## 2. Group Comparison (No Disease vs Disease)

| Feature | No Disease Mean (Median) | Disease Mean (Median) | Mean Diff (Disease − No Disease) |
|---|---|---|---|
| `age` | 52.59 (52.0) | 56.63 (58.0) | +4.04 |
| `trestbps` | 129.25 (130.0) | 134.57 (130.0) | +5.32 |
| `chol` | 242.64 (234.5) | 251.47 (249.0) | +8.83 |
| `thalach` | 158.38 (161.0) | 139.26 (142.0) | -19.12 |
| `oldpeak` | 0.59 (0.2) | 1.57 (1.4) | +0.99 |

## 3. Inferential Statistics — Numerical Group Tests

Shapiro–Wilk normality tests indicated non-normality (`p < 0.05`) in at least one group for every numerical feature. Therefore, **Mann–Whitney U** is selected as the primary non-parametric test alongside **Welch's t-test** for transparency, with rank-biserial correlation ($r_{rb}$) reported as effect size.

| Feature | Recommended Test | Welch t (p-value) | Mann–Whitney U (p-value) | Effect Size ($r_{rb}$) | Significant ($\alpha=0.05$) |
|---|---|---:|---:|---:|---|
| `age` | Mann-Whitney U | 4.030 (7.06e-05) | 14521.5 (3.92e-05) | -0.274 | Yes |
| `trestbps` | Mann-Whitney U | 2.615 (9.41e-03) | 13086.0 (2.60e-02) | -0.148 | Yes |
| `chol` | Mann-Whitney U | 1.492 (1.37e-01) | 12997.5 (3.54e-02) | -0.140 | Yes (non-parametric) |
| `thalach` | Mann-Whitney U | -7.858 (9.11e-14) | 5806.5 (1.86e-13) | 0.491 | Yes |
| `oldpeak` | Mann-Whitney U | 7.823 (2.20e-13) | 16759.0 (6.81e-13) | -0.470 | Yes |

*Note on `chol`*: Welch's t-test is non-significant (`p = 0.137`) due to right-skewness and high-value outliers, whereas Mann–Whitney U (`p = 0.035`) detects a modest rank shift (`r_rb = -0.140`). Statistical significance does not imply clinical importance.

## 4. Inferential Statistics — Categorical Chi-Square Tests

| Feature | $\chi^2$ | dof | p-value | Cramér's V | Min Expected Count | Expected $\ge 5$ | Significant ($\alpha=0.05$) |
|---|---:|---:|---:|---:|---:|---|---|
| `thal` | 82.685 | 2 | 1.11e-18 | 0.522 | 8.26 | Yes | Yes |
| `cp` | 81.816 | 3 | 1.25e-17 | 0.520 | 10.55 | Yes | Yes |
| `ca` | 72.617 | 3 | 1.17e-15 | 0.490 | 9.17 | Yes | Yes |
| `exang` | 54.686 | 1 | 1.41e-13 | 0.425 | 45.42 | Yes | Yes |
| `slope` | 45.785 | 2 | 1.14e-10 | 0.389 | 9.63 | Yes | Yes |
| `sex` | 22.043 | 1 | 2.67e-06 | 0.270 | 44.50 | Yes | Yes |
| `restecg` | 10.052 | 2 | 6.57e-03 | 0.182 | 1.83 | No (caution) | Yes |
| `fbs` | 0.077 | 1 | 7.81e-01 | 0.016 | 20.64 | Yes | No |

## 5. Correlation & Covariance (Numerical Features)

- **Pearson Correlation with `target_binary`**: `oldpeak` (`+0.4245`), `age` (`+0.2231`), `trestbps` (`+0.1508`), `chol` (`+0.0852`), `thalach` (`-0.4172`).
- **Covariance Matrix Highlights**: `age` and `thalach` covary negatively (`-81.42`, `r = -0.3938`); `chol` has the largest variance (`2680.85`) due to its wide scale (`126`–`564` mg/dl).
