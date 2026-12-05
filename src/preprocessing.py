"""Data loading, validation, cleaning, and quality reporting for HeartScope."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

DEFAULT_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "heart_cleveland_numeric_categories.csv"
FALLBACK_DATA_PATH = Path(__file__).resolve().parent.parent / "heart_cleveland_numeric_categories (2).csv"

NUMERIC_COLUMNS = ["age", "trestbps", "chol", "thalach", "oldpeak"]
CATEGORICAL_COLUMNS = ["sex", "cp", "fbs", "restecg", "exang", "slope", "ca", "thal"]
TARGET_COLUMN = "target"
EXPECTED_COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
    "thalach", "exang", "oldpeak", "slope", "ca", "thal", "target",
]

VALID_CATEGORIES: dict[str, set[int]] = {
    "sex": {0, 1},
    "cp": {1, 2, 3, 4},
    "fbs": {0, 1},
    "restecg": {0, 1, 2},
    "exang": {0, 1},
    "slope": {1, 2, 3},
    "ca": {0, 1, 2, 3},
    "thal": {3, 6, 7},
    "target": {0, 1, 2, 3, 4},
}

NUMERIC_BOUNDS: dict[str, tuple[float, float]] = {
    "age": (1.0, 120.0),
    "trestbps": (40.0, 300.0),
    "chol": (50.0, 700.0),
    "thalach": (40.0, 250.0),
    "oldpeak": (0.0, 15.0),
}

SEX_LABELS = {0: "Female", 1: "Male"}
CP_LABELS = {
    1: "Typical Angina",
    2: "Atypical Angina",
    3: "Non-Anginal Pain",
    4: "Asymptomatic",
}
FBS_LABELS = {0: "<= 120 mg/dl", 1: "> 120 mg/dl"}
RESTECG_LABELS = {
    0: "Normal",
    1: "ST-T Abnormality",
    2: "LV Hypertrophy",
}
EXANG_LABELS = {0: "No", 1: "Yes"}
SLOPE_LABELS = {1: "Upsloping", 2: "Flat", 3: "Downsloping"}
THAL_LABELS = {3: "Normal", 6: "Fixed Defect", 7: "Reversible Defect"}


def resolve_data_path(path: str | Path | None = None) -> Path:
    """Resolve the dataset path, falling back to the original workspace CSV if needed."""
    if path is not None:
        candidate = Path(path)
        if candidate.exists():
            return candidate
        raise FileNotFoundError(f"Dataset not found at: {candidate}")
    if DEFAULT_DATA_PATH.exists():
        return DEFAULT_DATA_PATH
    if FALLBACK_DATA_PATH.exists():
        return FALLBACK_DATA_PATH
    raise FileNotFoundError(
        f"Dataset not found at {DEFAULT_DATA_PATH} or {FALLBACK_DATA_PATH}."
    )


def load_raw_data(path: str | Path | None = None) -> pd.DataFrame:
    """Load the raw Cleveland Heart Disease dataset without modifying it."""
    resolved = resolve_data_path(path)
    return pd.read_csv(resolved)


def validate_schema_and_values(df: pd.DataFrame) -> dict[str, Any]:
    """Validate expected columns, categorical codes, and physiological bounds."""
    missing_cols = [c for c in EXPECTED_COLUMNS if c not in df.columns]
    extra_cols = [c for c in df.columns if c not in EXPECTED_COLUMNS]

    invalid_categories: dict[str, list[Any]] = {}
    for col, allowed in VALID_CATEGORIES.items():
        if col not in df.columns:
            continue
        non_null = df[col].dropna()
        invalid_vals = sorted({v for v in non_null if v not in allowed})
        if invalid_vals:
            invalid_categories[col] = invalid_vals

    impossible_values: dict[str, int] = {}
    for col, (low, high) in NUMERIC_BOUNDS.items():
        if col not in df.columns:
            continue
        non_null = df[col].dropna()
        count = int(((non_null < low) | (non_null > high)).sum())
        if count > 0:
            impossible_values[col] = count

    return {
        "schema_valid": len(missing_cols) == 0,
        "missing_columns": missing_cols,
        "extra_columns": extra_cols,
        "invalid_categories": invalid_categories,
        "impossible_values": impossible_values,
        "is_valid": (
            len(missing_cols) == 0
            and len(invalid_categories) == 0
            and len(impossible_values) == 0
        ),
    }


def detect_iqr_outliers(
    df: pd.DataFrame, columns: list[str] | None = None
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Detect outliers using the 1.5 * IQR rule.

    Returns a tuple of (summary_df, boolean_mask_df).
    """
    cols = columns or NUMERIC_COLUMNS
    rows = []
    mask = pd.DataFrame(False, index=df.index, columns=cols)

    for col in cols:
        series = df[col].dropna()
        q1 = float(series.quantile(0.25))
        q3 = float(series.quantile(0.75))
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        col_mask = (df[col] < lower) | (df[col] > upper)
        mask[col] = col_mask.fillna(False)
        count = int(mask[col].sum())
        rows.append(
            {
                "Feature": col,
                "Q1": round(q1, 2),
                "Q3": round(q3, 2),
                "IQR": round(iqr, 2),
                "Lower Bound": round(lower, 2),
                "Upper Bound": round(upper, 2),
                "Outliers": count,
                "Outlier %": round((count / len(df)) * 100, 2) if len(df) else 0.0,
            }
        )

    return pd.DataFrame(rows).set_index("Feature"), mask


def clean_data(raw_df: pd.DataFrame) -> pd.DataFrame:
    """Clean the raw dataset while preserving original target categories and outliers."""
    df = raw_df.copy()

    # Remove exact duplicate rows
    df = df.drop_duplicates().reset_index(drop=True)

    # Impute categorical missing values with mode; numerical with median
    for col in CATEGORICAL_COLUMNS:
        if col in df.columns and df[col].isnull().any():
            df[col] = df[col].fillna(df[col].mode().iloc[0])

    for col in NUMERIC_COLUMNS:
        if col in df.columns and df[col].isnull().any():
            df[col] = df[col].fillna(df[col].median())

    # Cast categorical and target columns to integer codes
    for col in CATEGORICAL_COLUMNS + [TARGET_COLUMN]:
        if col in df.columns:
            df[col] = df[col].astype(int)

    # Create binary target without overwriting original 0-4 target
    df["target_binary"] = (df[TARGET_COLUMN] > 0).astype(int)
    df["status"] = df["target_binary"].map({0: "No Disease", 1: "Disease"})

    # Human-readable labels for exploration and visualization
    df["sex_name"] = df["sex"].map(SEX_LABELS)
    df["cp_label"] = df["cp"].map(CP_LABELS)
    df["restecg_label"] = df["restecg"].map(RESTECG_LABELS)
    df["slope_label"] = df["slope"].map(SLOPE_LABELS)
    df["thal_label"] = df["thal"].map(THAL_LABELS)
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 29, 39, 49, 59, 69, 120],
        labels=["Below 30", "30-39", "40-49", "50-59", "60-69", "70+"],
    )

    return df


def build_quality_report_data(
    raw_df: pd.DataFrame, cleaned_df: pd.DataFrame
) -> dict[str, Any]:
    """Compute before/after data quality metrics for reporting and dashboard display."""
    validation = validate_schema_and_values(raw_df)
    outlier_summary, outlier_mask = detect_iqr_outliers(cleaned_df)
    missing_by_col = raw_df.isnull().sum()
    imputed_values = {
        col: raw_df[col].mode().iloc[0]
        for col in raw_df.columns
        if raw_df[col].isnull().any()
    }

    return {
        "raw_shape": raw_df.shape,
        "cleaned_shape": cleaned_df.shape,
        "total_missing_raw": int(missing_by_col.sum()),
        "total_missing_cleaned": int(cleaned_df.isnull().sum().sum()),
        "missing_by_column": missing_by_col[missing_by_col > 0].to_dict(),
        "imputed_values": imputed_values,
        "duplicates_found": int(raw_df.duplicated().sum()),
        "validation": validation,
        "outlier_summary": outlier_summary,
        "rows_with_any_outlier": int(outlier_mask.any(axis=1).sum()),
    }
