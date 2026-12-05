"""Reusable Matplotlib visualizations for HeartScope."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.preprocessing import NUMERIC_COLUMNS

NAVY = "#1B2A4A"
TEAL = "#2A9D8F"
CORAL = "#E76F51"
SLATE = "#457B9D"
AMBER = "#E9C46A"
PLUM = "#6D597A"

STATUS_COLORS = {"No Disease": TEAL, "Disease": CORAL}

FEATURE_META = {
    "age": ("Age Distribution", "Age (years)"),
    "trestbps": ("Resting Blood Pressure Distribution", "Resting Blood Pressure (mm Hg)"),
    "chol": ("Serum Cholesterol Distribution", "Serum Cholesterol (mg/dl)"),
    "thalach": ("Maximum Heart Rate Distribution", "Maximum Heart Rate Achieved (bpm)"),
    "oldpeak": ("ST Depression (Oldpeak) Distribution", "ST Depression (mm)"),
}


def _style_ax(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)


def plot_numeric_histogram(
    df: pd.DataFrame,
    column: str,
    title: str | None = None,
    xlabel: str | None = None,
    color: str = SLATE,
    bins: int = 15,
) -> plt.Figure:
    """Plot a histogram for a numerical feature with mean and median markers."""
    default_title, default_xlabel = FEATURE_META.get(column, (f"{column} Distribution", column))
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    series = df[column].dropna()
    ax.hist(series, bins=bins, color=color, edgecolor="white", alpha=0.9)
    mean_val = series.mean()
    median_val = series.median()
    ax.axvline(mean_val, color=NAVY, linestyle="--", linewidth=1.6, label=f"Mean: {mean_val:.1f}")
    ax.axvline(median_val, color=CORAL, linestyle=":", linewidth=1.8, label=f"Median: {median_val:.1f}")
    ax.set_title(title or default_title, fontsize=12, fontweight="bold", color=NAVY)
    ax.set_xlabel(xlabel or default_xlabel, fontsize=10)
    ax.set_ylabel("Patient Count", fontsize=10)
    ax.legend(frameon=False, fontsize=9)
    _style_ax(ax)
    fig.tight_layout()
    return fig


def plot_gender_distribution(df: pd.DataFrame) -> plt.Figure:
    """Plot patient count by gender."""
    counts = df["sex_name"].value_counts()
    fig, ax = plt.subplots(figsize=(6.0, 4.2))
    bars = ax.bar(counts.index, counts.values, color=[SLATE, AMBER][: len(counts)], edgecolor="white", width=0.55)
    total = len(df)
    for bar in bars:
        h = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + 2,
            f"{int(h)} ({h / total * 100:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )
    ax.set_title("Gender Distribution", fontsize=12, fontweight="bold", color=NAVY)
    ax.set_xlabel("Sex", fontsize=10)
    ax.set_ylabel("Patient Count", fontsize=10)
    ax.set_ylim(0, counts.max() * 1.15)
    _style_ax(ax)
    fig.tight_layout()
    return fig


def plot_disease_status_distribution(df: pd.DataFrame) -> plt.Figure:
    """Plot Disease vs No Disease distribution."""
    order = ["No Disease", "Disease"]
    counts = df["status"].value_counts().reindex(order, fill_value=0)
    fig, ax = plt.subplots(figsize=(6.0, 4.2))
    colors = [STATUS_COLORS[k] for k in counts.index]
    bars = ax.bar(counts.index, counts.values, color=colors, edgecolor="white", width=0.55)
    total = len(df)
    for bar in bars:
        h = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + 2,
            f"{int(h)} ({h / total * 100:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )
    ax.set_title("Disease vs No Disease Distribution", fontsize=12, fontweight="bold", color=NAVY)
    ax.set_xlabel("Diagnosis Status", fontsize=10)
    ax.set_ylabel("Patient Count", fontsize=10)
    ax.set_ylim(0, counts.max() * 1.15)
    _style_ax(ax)
    fig.tight_layout()
    return fig


def plot_target_categories(df: pd.DataFrame) -> plt.Figure:
    """Plot original target categories (0 to 4)."""
    counts = df["target"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(6.2, 4.2))
    colors = [TEAL if idx == 0 else CORAL for idx in counts.index]
    bars = ax.bar(counts.index.astype(str), counts.values, color=colors, edgecolor="white", width=0.6)
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{int(h)}", ha="center", va="bottom", fontsize=9)
    ax.set_title("Heart Disease Severity Categories (Target 0–4)", fontsize=12, fontweight="bold", color=NAVY)
    ax.set_xlabel("Target Category (0 = No Disease, 1–4 = Severity)", fontsize=10)
    ax.set_ylabel("Patient Count", fontsize=10)
    ax.set_ylim(0, counts.max() * 1.15)
    _style_ax(ax)
    fig.tight_layout()
    return fig


def plot_grouped_bar_vs_disease(
    df: pd.DataFrame, group_col: str, title: str, xlabel: str, rotation: int = 0
) -> plt.Figure:
    """Plot a grouped bar chart comparing No Disease vs Disease across a categorical column."""
    ct = pd.crosstab(df[group_col], df["status"])
    for col in ["No Disease", "Disease"]:
        if col not in ct.columns:
            ct[col] = 0
    ct = ct[["No Disease", "Disease"]]

    fig, ax = plt.subplots(figsize=(7.0, 4.4))
    x = np.arange(len(ct.index))
    width = 0.36
    b1 = ax.bar(x - width / 2, ct["No Disease"], width, label="No Disease", color=TEAL, edgecolor="white")
    b2 = ax.bar(x + width / 2, ct["Disease"], width, label="Disease", color=CORAL, edgecolor="white")

    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            if h > 0:
                ax.text(bar.get_x() + bar.get_width() / 2, h + 0.8, f"{int(h)}", ha="center", va="bottom", fontsize=8)

    ax.set_xticks(x)
    ax.set_xticklabels(ct.index.astype(str), rotation=rotation, ha="right" if rotation else "center")
    ax.set_title(title, fontsize=12, fontweight="bold", color=NAVY)
    ax.set_xlabel(xlabel, fontsize=10)
    ax.set_ylabel("Patient Count", fontsize=10)
    ax.legend(frameon=False)
    ax.set_ylim(0, max(ct.values.max(), 1) * 1.18)
    _style_ax(ax)
    fig.tight_layout()
    return fig


def plot_chest_pain_distribution(df: pd.DataFrame) -> plt.Figure:
    """Plot chest pain category distribution."""
    counts = df["cp_label"].value_counts()
    fig, ax = plt.subplots(figsize=(6.8, 4.2))
    bars = ax.bar(counts.index, counts.values, color=SLATE, edgecolor="white", width=0.55)
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{int(h)}", ha="center", va="bottom", fontsize=9)
    ax.set_title("Chest Pain Category Distribution", fontsize=12, fontweight="bold", color=NAVY)
    ax.set_xlabel("Chest Pain Type", fontsize=10)
    ax.set_ylabel("Patient Count", fontsize=10)
    ax.tick_params(axis="x", rotation=15)
    ax.set_ylim(0, counts.max() * 1.15)
    _style_ax(ax)
    fig.tight_layout()
    return fig


def plot_scatter_by_status(
    df: pd.DataFrame, x_col: str, y_col: str, title: str, xlabel: str, ylabel: str
) -> plt.Figure:
    """Plot a scatter plot of two numerical features colored by disease status."""
    fig, ax = plt.subplots(figsize=(6.5, 4.4))
    for status, color in STATUS_COLORS.items():
        subset = df[df["status"] == status]
        ax.scatter(
            subset[x_col],
            subset[y_col],
            label=status,
            color=color,
            alpha=0.72,
            edgecolors="white",
            linewidth=0.5,
            s=48,
        )
    ax.set_title(title, fontsize=12, fontweight="bold", color=NAVY)
    ax.set_xlabel(xlabel, fontsize=10)
    ax.set_ylabel(ylabel, fontsize=10)
    ax.legend(frameon=False)
    _style_ax(ax)
    ax.grid(axis="x", linestyle="--", alpha=0.2)
    fig.tight_layout()
    return fig


def plot_numeric_boxplots(df: pd.DataFrame) -> plt.Figure:
    """Plot individual boxplots for each numerical feature with independent y-axes."""
    fig, axes = plt.subplots(1, len(NUMERIC_COLUMNS), figsize=(14, 4.0))
    for ax, col in zip(axes, NUMERIC_COLUMNS):
        ax.boxplot(
            df[col].dropna(),
            patch_artist=True,
            boxprops={"facecolor": SLATE, "alpha": 0.75},
            medianprops={"color": CORAL, "linewidth": 2},
            flierprops={"marker": "o", "markersize": 4, "markerfacecolor": CORAL, "alpha": 0.7},
        )
        ax.set_title(col, fontsize=11, fontweight="bold", color=NAVY)
        ax.set_xticks([])
        _style_ax(ax)
    fig.suptitle("Numerical Feature Distributions & Outliers (Independent Scales)", fontsize=13, fontweight="bold", color=NAVY, y=1.02)
    fig.tight_layout()
    return fig


def plot_correlation_heatmap(corr_matrix: pd.DataFrame, title: str = "Numerical Feature Correlation Heatmap") -> plt.Figure:
    """Plot an annotated Pearson correlation heatmap."""
    fig, ax = plt.subplots(figsize=(7.2, 5.6))
    im = ax.imshow(corr_matrix.values, cmap="coolwarm", vmin=-1, vmax=1)
    n = len(corr_matrix)
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels(corr_matrix.columns, rotation=45, ha="right", fontsize=9)
    ax.set_yticklabels(corr_matrix.index, fontsize=9)

    for i in range(n):
        for j in range(n):
            val = corr_matrix.iloc[i, j]
            text_color = "white" if abs(val) > 0.55 else "#111111"
            ax.text(j, i, f"{val:.2f}", ha="center", va="center", color=text_color, fontsize=8)

    ax.set_title(title, fontsize=12, fontweight="bold", color=NAVY, pad=12)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    return fig


def export_eda_charts(df: pd.DataFrame, output_dir: str | Path) -> list[Path]:
    """Generate and save all 14 core EDA charts to disk."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    charts: list[tuple[str, plt.Figure]] = [
        ("01_age_distribution.png", plot_numeric_histogram(df, "age", color=PLUM)),
        ("02_gender_distribution.png", plot_gender_distribution(df)),
        ("03_disease_status_distribution.png", plot_disease_status_distribution(df)),
        ("04_target_categories.png", plot_target_categories(df)),
        ("05_age_group_vs_disease.png", plot_grouped_bar_vs_disease(df, "age_group", "Age Group vs Heart Disease", "Age Group")),
        ("06_cholesterol_distribution.png", plot_numeric_histogram(df, "chol", color=SLATE)),
        ("07_trestbps_distribution.png", plot_numeric_histogram(df, "trestbps", color=CORAL)),
        ("08_thalach_distribution.png", plot_numeric_histogram(df, "thalach", color=TEAL)),
        ("09_chest_pain_distribution.png", plot_chest_pain_distribution(df)),
        ("10_gender_vs_disease.png", plot_grouped_bar_vs_disease(df, "sex_name", "Gender vs Heart Disease", "Sex")),
        ("11_age_vs_thalach.png", plot_scatter_by_status(df, "age", "thalach", "Age vs Maximum Heart Rate", "Age (years)", "Max Heart Rate (bpm)")),
        ("12_chol_vs_age.png", plot_scatter_by_status(df, "age", "chol", "Cholesterol vs Age", "Age (years)", "Cholesterol (mg/dl)")),
        ("13_numeric_boxplots.png", plot_numeric_boxplots(df)),
        ("14_correlation_heatmap.png", plot_correlation_heatmap(df[NUMERIC_COLUMNS + ["target_binary"]].corr())),
    ]

    saved_paths: list[Path] = []
    for filename, fig in charts:
        path = out / filename
        fig.savefig(path, dpi=150, bbox_inches="tight")
        plt.close(fig)
        saved_paths.append(path)
    return saved_paths
