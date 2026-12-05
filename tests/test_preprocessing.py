"""Unit tests for src/preprocessing.py."""

import unittest

import pandas as pd

from src.preprocessing import (
    NUMERIC_COLUMNS,
    build_quality_report_data,
    clean_data,
    detect_iqr_outliers,
    load_raw_data,
    validate_schema_and_values,
)


class TestPreprocessing(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw_df = load_raw_data()
        cls.cleaned_df = clean_data(cls.raw_df)

    def test_raw_data_dimensions(self) -> None:
        self.assertEqual(self.raw_df.shape, (303, 14))
        self.assertEqual(int(self.raw_df.isnull().sum().sum()), 6)
        self.assertEqual(int(self.raw_df.duplicated().sum()), 0)

    def test_validation_passes_on_raw_data(self) -> None:
        result = validate_schema_and_values(self.raw_df)
        self.assertTrue(result["schema_valid"])
        self.assertTrue(result["is_valid"])
        self.assertEqual(result["invalid_categories"], {})
        self.assertEqual(result["impossible_values"], {})

    def test_cleaning_preserves_rows_and_original_target(self) -> None:
        self.assertEqual(len(self.cleaned_df), 303)
        self.assertEqual(int(self.cleaned_df.isnull().sum().sum()), 0)
        self.assertTrue((self.cleaned_df["target"] == self.raw_df["target"]).all())
        self.assertEqual(set(self.cleaned_df["target_binary"].unique()), {0, 1})
        self.assertEqual(int(self.cleaned_df["target_binary"].sum()), 139)

    def test_age_group_boundaries(self) -> None:
        sample = pd.DataFrame(
            {
                "age": [29.0, 30.0, 39.0, 40.0, 70.0],
                "sex": [1, 1, 0, 0, 1],
                "cp": [1, 2, 3, 4, 1],
                "trestbps": [120, 120, 120, 120, 120],
                "chol": [200, 200, 200, 200, 200],
                "fbs": [0, 0, 0, 0, 0],
                "restecg": [0, 0, 0, 0, 0],
                "thalach": [150, 150, 150, 150, 150],
                "exang": [0, 0, 0, 0, 0],
                "oldpeak": [0.0, 0.0, 0.0, 0.0, 0.0],
                "slope": [1, 1, 1, 1, 1],
                "ca": [0, 0, 0, 0, 0],
                "thal": [3, 3, 3, 3, 3],
                "target": [0, 1, 0, 2, 0],
            }
        )
        cleaned = clean_data(sample)
        self.assertEqual(
            list(cleaned["age_group"].astype(str)),
            ["Below 30", "30-39", "30-39", "40-49", "70+"],
        )

    def test_iqr_outlier_counts(self) -> None:
        summary, mask = detect_iqr_outliers(self.cleaned_df, NUMERIC_COLUMNS)
        self.assertEqual(int(summary.loc["age", "Outliers"]), 0)
        self.assertEqual(int(summary.loc["trestbps", "Outliers"]), 9)
        self.assertEqual(int(summary.loc["chol", "Outliers"]), 5)
        self.assertEqual(int(summary.loc["thalach", "Outliers"]), 1)
        self.assertEqual(int(summary.loc["oldpeak", "Outliers"]), 5)
        self.assertEqual(mask.shape, (303, 5))

    def test_quality_report_data(self) -> None:
        report = build_quality_report_data(self.raw_df, self.cleaned_df)
        self.assertEqual(report["total_missing_raw"], 6)
        self.assertEqual(report["total_missing_cleaned"], 0)
        self.assertEqual(report["missing_by_column"], {"ca": 4, "thal": 2})


if __name__ == "__main__":
    unittest.main()
