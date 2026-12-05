"""Descriptive and inferential statistical analysis for HeartScope."""

from __future__ import annotations

import math
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats

from src.preprocessing import CATEGORICAL_COLUMNS, NUMERIC_COLUMNS


def compute_descriptive_stats(
    df: pd.DataFrame, columns: list[str] | None = None
) -> pd.DataFrame:
    """Compute comprehensive descriptive statistics for numerical columns."""
    cols = columns or NUMERIC_COLUMNS
    rows: list[dict[str, Any]] = []
    for col in cols:
        s = df[col].dropna()
        q1 = float(s.quantile(0.25))
        q3 = float(s.quantile(0.75))
        min_v = float(s.min())
        max_v = float(s.max())
        mode_vals = s.mode()
        mode_v = float(mode_vals.iloc[0]) if not mode_vals.empty else float("nan")
        rows.append(
            {
                "Feature": col,
                "Count": int(s.count()),
                "Mean": round(float(s.mean()), 2),
                "Median": round(float(s.median()), 2),
                "Mode": round(mode_v, 2),
                "Min": round(min_v, 2),
                "Max": round(max_v, 2),
                "Range": round(max_v - min_v, 2),
                "Variance": round(float(s.var(ddof=1)), 2),
                "Std Dev": round(float(s.std(ddof=1)), 2),
                "Q1 (25%)": round(q1, 2),
                "Q3 (75%)": round(q3, 2),
                "IQR": round(q3 - q1, 2),
            }
        )
    return pd.DataFrame(rows).set_index("Feature")


def compute_group_comparison(
    df: pd.DataFrame, columns: list[str] | None = None
) -> pd.DataFrame:
    """Compare numerical features between No Disease and Disease groups."""
    cols = columns or NUMERIC_COLUMNS
    rows: list[dict[str, Any]] = []
    no_dis = df[df["target_binary"] == 0]
    dis = df[df["target_binary"] == 1]

    for col in cols:
        s0 = no_dis[col].dropna()
        s1 = dis[col].dropna()
        rows.append(
            {
                "Feature": col,
                "No Disease Mean": round(float(s0.mean()), 2),
                "No Disease Median": round(float(s0.median()), 2),
                "No Disease Std": round(float(s0.std(ddof=1)), 2),
                "Disease Mean": round(float(s1.mean()), 2),
                "Disease Median": round(float(s1.median()), 2),
                "Disease Std": round(float(s1.std(ddof=1)), 2),
                "Mean Diff (Disease - No Disease)": round(float(s1.mean() - s0.mean()), 2),
            }
        )
    return pd.DataFrame(rows).set_index("Feature")


def compute_correlation_and_covariance(df: pd.DataFrame) -> dict[str, Any]:
    """Compute correlation matrix, target correlations, and covariance matrix for numerical features."""
    corr_cols = NUMERIC_COLUMNS + ["target_binary"]
    corr_matrix = df[corr_cols].corr(method="pearson")
    target_corr = (
        corr_matrix["target_binary"]
        .drop("target_binary")
        .sort_values(ascending=False)
        .to_frame("Pearson r with Disease (Binary)")
    )
    cov_matrix = df[NUMERIC_COLUMNS].cov()
    return {
        "corr_matrix": corr_matrix,
        "target_corr": target_corr,
        "cov_matrix": cov_matrix,
    }


def _cohens_d(x: pd.Series, y: pd.Series) -> float:
    nx, ny = len(x), len(y)
    vx, vy = float(x.var(ddof=1)), float(y.var(ddof=1))
    pooled_var = ((nx - 1) * vx + (ny - 1) * vy) / (nx + ny - 2)
    if pooled_var <= 0:
        return 0.0
    return float((x.mean() - y.mean()) / math.sqrt(pooled_var))


def run_numerical_hypothesis_tests(
    df: pd.DataFrame, columns: list[str] | None = None
) -> pd.DataFrame:
    """Run normality checks, Welch's t-test, and Mann-Whitney U test for numerical features."""
    cols = columns or NUMERIC_COLUMNS
    g0 = df[df["target_binary"] == 0]
    g1 = df[df["target_binary"] == 1]
    rows: list[dict[str, Any]] = []

    for col in cols:
        s0 = g0[col].dropna()
        s1 = g1[col].dropna()

        _, p_norm0 = stats.shapiro(s0) if len(s0) >= 3 else (0.0, 0.0)
        _, p_norm1 = stats.shapiro(s1) if len(s1) >= 3 else (0.0, 0.0)
        both_normal = (p_norm0 >= 0.05) and (p_norm1 >= 0.05)

        t_stat, t_p = stats.ttest_ind(s1, s0, equal_var=False)
        u_stat, u_p = stats.mannwhitneyu(s1, s0, alternative="two-sided")

        d_val = _cohens_d(s1, s0)
        rank_biserial = 1.0 - (2.0 * float(u_stat)) / (len(s1) * len(s0))

        recommended = "Welch's t-test" if both_normal else "Mann-Whitney U"
        primary_p = float(t_p if both_normal else u_p)
        effect_label = f"d = {d_val:.3f}" if both_normal else f"r_rb = {rank_biserial:.3f}"

        rows.append(
            {
                "Feature": col,
                "Recommended Test": recommended,
                "Normality (Shapiro p)": f"No:{p_norm0:.3g}, Yes:{p_norm1:.3g}",
                "Welch t-stat": round(float(t_stat), 3),
                "Welch p-value": float(f"{t_p:.4g}"),
                "Mann-Whitney U": round(float(u_stat), 1),
                "Mann-Whitney p-value": float(f"{u_p:.4g}"),
                "Primary p-value": float(f"{primary_p:.4g}"),
                "Effect Size": effect_label,
                "Significant (alpha=0.05)": primary_p < 0.05,
            }
        )

    return pd.DataFrame(rows).set_index("Feature")


def run_categorical_chi_square_tests(
    df: pd.DataFrame, cat_columns: list[str] | None = None
) -> pd.DataFrame:
    """Run Chi-square tests of independence and Cramér's V against disease status."""
    cols = cat_columns or CATEGORICAL_COLUMNS
    rows: list[dict[str, Any]] = []

    for col in cols:
        ct = pd.crosstab(df[col], df["status"])
        chi2, p_val, dof, expected = stats.chi2_contingency(ct)
        n = int(ct.values.sum())
        min_dim = min(ct.shape) - 1
        cramers_v = math.sqrt(chi2 / (n * min_dim)) if (n > 0 and min_dim > 0) else 0.0
        min_expected = float(np.min(expected))
        rows.append(
            {
                "Feature": col,
                "Chi2 Statistic": round(float(chi2), 3),
                "dof": int(dof),
                "p-value": float(f"{p_val:.4g}"),
                "Cramers V": round(cramers_v, 3),
                "Min Expected Count": round(min_expected, 2),
                "Expected >= 5": min_expected >= 5.0,
                "Significant (alpha=0.05)": p_val < 0.05,
            }
        )

    return pd.DataFrame(rows).set_index("Feature").sort_values("Cramers V", ascending=False)


def compute_grouped_summary(
    df: pd.DataFrame, group_col: str, value_col: str
) -> pd.DataFrame:
    """Compute grouped summary statistics for an interactive selection."""
    return (
        df.groupby(group_col, observed=True)[value_col]
        .agg(["count", "mean", "median", "std", "min", "max"])
        .round(2)
    )
