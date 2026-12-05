# Phase 0 — Technical Debt & Issues Report

## 1. Critical Blockers
1. **Dataset Filename Mismatch**: `app.py` reads `"heart_cleveland_numeric_categories.csv"`, whereas the workspace file is named `"heart_cleveland_numeric_categories (2).csv"`. Running `app.py` as-is raises `FileNotFoundError`.
2. **Missing Project Files on Disk**: `app.py`, `requirements.txt`, `.gitignore`, `README.md`, and `.git` do not yet exist in the workspace directory.
3. **Missing Optional Dependencies**: `scipy`, `seaborn`, `scikit-learn`, `pytest`, and `python-pptx` are not installed in the active Python 3.15.2 environment.

## 2. Analytical & Statistical Debt
1. **Categorical Variables in Correlation/Covariance Matrices**: `app.py` runs `df[raw.columns].corr()` and `.cov()` on all 14 columns. Applying Pearson correlation and covariance to nominal categories like `cp`, `restecg`, and `thal` is statistically inappropriate; continuous numerical features should be analyzed separately from categorical associations (Chi-square / Cramér's V).
2. **`age_group` Bin Boundary Ambiguity**: `pd.cut(..., bins=[0, 30, 40, 50, 60, 70, 100], labels=["Below 30", ...])` uses `right=True` by default, placing age 30 into `"Below 30"` rather than `"30-40"`.
3. **Lack of Inferential Statistics**: No hypothesis tests (t-test / Mann-Whitney U for numerical features, Chi-square for categorical features) or p-value / effect-size reporting exist.
4. **No Binary Numeric Target**: `app.py` creates `status` ("Disease" / "No Disease") as a string, but lacks an explicit integer `target_binary` (`0` / `1`) column for clean statistical and modeling pipelines.

## 3. Visualization & UX Debt
1. **Unscaled Multi-Feature Boxplot**: `show_chart(df[NUMBER_COLUMNS], "box", ...)` plots `chol` (up to 564) and `oldpeak` (0–6.2) on the same y-axis, compressing `oldpeak` into an unreadable line.
2. **Missing Axis Labels & Legends**: `show_chart` sets titles only, omitting x-axis and y-axis labels.
3. **Unlabeled Categorical Codes**: Charts for `cp`, `restecg`, `slope`, and `thal` display raw numeric codes (`1.0`, `2.0`, etc.) without human-readable clinical labels.
4. **Incomplete EDA Coverage**: Missing `thalach` distribution, `oldpeak` distribution, `age_group` vs disease, and `sex` vs disease charts.

## 4. Engineering & Maintainability Debt
1. **Monolithic Script**: Data loading, cleaning, statistics, charting, and UI layout are coupled in `app.py`.
2. **No Automated Tests**: Zero unit tests for preprocessing, outlier detection, or statistics.
3. **No Reproducible Documentation**: Missing data dictionary, methodology, and setup instructions.
