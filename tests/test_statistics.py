"""Unit tests for src/statistics.py and src/insights.py."""

import unittest

from src.insights import generate_key_findings
from src.preprocessing import NUMERIC_COLUMNS, clean_data, load_raw_data
from src.statistics import (
    compute_correlation_and_covariance,
    compute_descriptive_stats,
    compute_group_comparison,
    run_categorical_chi_square_tests,
    run_numerical_hypothesis_tests,
)


class TestStatistics(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.df = clean_data(load_raw_data())
        cls.desc = compute_descriptive_stats(cls.df)
        cls.group_comp = compute_group_comparison(cls.df)
        cls.corr_cov = compute_correlation_and_covariance(cls.df)
        cls.num_tests = run_numerical_hypothesis_tests(cls.df)
        cls.cat_tests = run_categorical_chi_square_tests(cls.df)

    def test_descriptive_stats_columns_and_values(self) -> None:
        self.assertEqual(list(self.desc.index), NUMERIC_COLUMNS)
        for col in ["Count", "Mean", "Median", "Mode", "Min", "Max", "Range", "Variance", "Std Dev", "Q1 (25%)", "Q3 (75%)", "IQR"]:
            self.assertIn(col, self.desc.columns)
        self.assertEqual(int(self.desc.loc["age", "Count"]), 303)
        self.assertAlmostEqual(float(self.desc.loc["age", "Range"]), 48.0, places=2)

    def test_correlation_and_covariance(self) -> None:
        corr = self.corr_cov["corr_matrix"]
        self.assertEqual(corr.shape, (6, 6))
        self.assertAlmostEqual(float(corr.loc["age", "thalach"]), self.df["age"].corr(self.df["thalach"]), places=6)
        cov = self.corr_cov["cov_matrix"]
        self.assertEqual(cov.shape, (5, 5))

    def test_hypothesis_tests_run_and_return_pvalues(self) -> None:
        self.assertEqual(len(self.num_tests), 5)
        self.assertTrue((self.num_tests["Primary p-value"] >= 0).all())
        self.assertTrue((self.num_tests["Primary p-value"] <= 1).all())
        self.assertEqual(len(self.cat_tests), 8)
        self.assertTrue((self.cat_tests["Cramers V"] >= 0).all())

    def test_insights_engine(self) -> None:
        findings = generate_key_findings(self.df, self.group_comp, self.num_tests, self.cat_tests)
        self.assertGreaterEqual(len(findings), 6)
        for item in findings:
            self.assertIn("headline", item)
            self.assertIn("supporting_stats", item)
            self.assertIn("limitation", item)


if __name__ == "__main__":
    unittest.main()
