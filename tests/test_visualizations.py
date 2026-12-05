"""Unit tests for src/visualizations.py and filtering edge cases."""

import tempfile
import unittest
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.preprocessing import NUMERIC_COLUMNS, clean_data, load_raw_data
from src.visualizations import (
    export_eda_charts,
    plot_chest_pain_distribution,
    plot_correlation_heatmap,
    plot_disease_status_distribution,
    plot_gender_distribution,
    plot_grouped_bar_vs_disease,
    plot_numeric_boxplots,
    plot_numeric_histogram,
    plot_scatter_by_status,
    plot_target_categories,
)


class TestVisualizations(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.df = clean_data(load_raw_data())

    def test_individual_charts_render(self) -> None:
        figs = [
            plot_numeric_histogram(self.df, "age"),
            plot_gender_distribution(self.df),
            plot_disease_status_distribution(self.df),
            plot_target_categories(self.df),
            plot_grouped_bar_vs_disease(self.df, "age_group", "Age vs Disease", "Age"),
            plot_chest_pain_distribution(self.df),
            plot_scatter_by_status(self.df, "age", "thalach", "Age vs Thalach", "Age", "Thalach"),
            plot_numeric_boxplots(self.df),
            plot_correlation_heatmap(self.df[NUMERIC_COLUMNS + ["target_binary"]].corr()),
        ]
        for fig in figs:
            self.assertIsNotNone(fig)
            plt.close(fig)

    def test_export_eda_charts(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = export_eda_charts(self.df, Path(tmpdir))
            self.assertEqual(len(paths), 14)
            for p in paths:
                self.assertTrue(p.exists())
                self.assertGreater(p.stat().st_size, 0)

    def test_empty_filter_result(self) -> None:
        filtered = self.df[(self.df["age"] > 90) & (self.df["sex_name"] == "Female")]
        self.assertTrue(filtered.empty)


if __name__ == "__main__":
    unittest.main()
