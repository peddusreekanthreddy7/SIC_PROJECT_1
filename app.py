"""HeartScope — Heart Disease Data Analytics and Visualization Platform."""

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from src.insights import generate_key_findings
from src.preprocessing import (
    NUMERIC_COLUMNS,
    build_quality_report_data,
    clean_data,
    load_raw_data,
)
from src.statistics import (
    compute_correlation_and_covariance,
    compute_descriptive_stats,
    compute_group_comparison,
    compute_grouped_summary,
    run_categorical_chi_square_tests,
    run_numerical_hypothesis_tests,
)
from src.visualizations import (
    CORAL,
    NAVY,
    PLUM,
    SLATE,
    TEAL,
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

st.set_page_config(
    page_title="HeartScope — Heart Disease Analytics",
    page_icon="❤️",
    layout="wide",
)

st.markdown(
    f"""
    <style>
    .hero-box {{
        background-color: {NAVY};
        color: #FFFFFF;
        padding: 1.25rem 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }}
    .hero-title {{
        font-size: 1.75rem;
        font-weight: 700;
        margin: 0;
    }}
    .hero-sub {{
        font-size: 0.98rem;
        color: #DCE4F0;
        margin-top: 0.3rem;
    }}
    .finding-card {{
        background-color: #F7F9FC;
        color: #1F2937;
        border-left: 4px solid {TEAL};
        padding: 0.9rem 1.1rem;
        border-radius: 6px;
        margin-bottom: 0.75rem;
    }}
    .finding-card strong {{
        color: {NAVY};
    }}
    .finding-card span {{
        color: #1F2937;
    }}
    .finding-card small {{
        color: #4B5563;
    }}
    .finding-cat {{
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        color: {NAVY};
        letter-spacing: 0.04em;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_analytics_bundle():
    raw_df = load_raw_data()
    cleaned_df = clean_data(raw_df)
    quality = build_quality_report_data(raw_df, cleaned_df)
    desc_stats = compute_descriptive_stats(cleaned_df)
    group_comp = compute_group_comparison(cleaned_df)
    corr_cov = compute_correlation_and_covariance(cleaned_df)
    num_tests = run_numerical_hypothesis_tests(cleaned_df)
    cat_tests = run_categorical_chi_square_tests(cleaned_df)
    findings = generate_key_findings(cleaned_df, group_comp, num_tests, cat_tests)
    return {
        "raw": raw_df,
        "df": cleaned_df,
        "quality": quality,
        "desc_stats": desc_stats,
        "group_comp": group_comp,
        "corr_cov": corr_cov,
        "num_tests": num_tests,
        "cat_tests": cat_tests,
        "findings": findings,
    }


def render_fig(fig: plt.Figure) -> None:
    st.pyplot(fig)
    plt.close(fig)


try:
    bundle = load_analytics_bundle()
except FileNotFoundError as exc:
    st.error(f"Dataset could not be loaded: {exc}")
    st.stop()

raw = bundle["raw"]
df = bundle["df"]
quality = bundle["quality"]

st.markdown(
    """
    <div class="hero-box">
        <div class="hero-title">HeartScope — Heart Disease Data Analytics Platform</div>
        <div class="hero-sub">Turning Cardiovascular Data into Meaningful Insights</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.title("HeartScope")
page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Data Quality",
        "Exploratory Analysis",
        "Statistical Insights",
        "Patient Explorer",
        "About the Project",
    ],
)

# ==================== 1. OVERVIEW ====================
if page == "Overview":
    st.header("Overview")
    st.write(
        "Interactive exploratory and statistical analysis of the Cleveland Heart Disease dataset "
        "(educational analytics platform; not intended for medical diagnosis)."
    )

    total_n = len(df)
    disease_n = int((df["target_binary"] == 1).sum())
    no_disease_n = int((df["target_binary"] == 0).sum())

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Patients", total_n)
    c2.metric("Disease Records", f"{disease_n} ({disease_n / total_n * 100:.1f}%)")
    c3.metric("No-Disease Records", f"{no_disease_n} ({no_disease_n / total_n * 100:.1f}%)")
    c4.metric("Average Age", f"{df['age'].mean():.1f} yrs")
    c5.metric("Avg Cholesterol", f"{df['chol'].mean():.1f} mg/dl")

    col_a, col_b = st.columns(2)
    with col_a:
        render_fig(plot_disease_status_distribution(df))
    with col_b:
        render_fig(plot_target_categories(df))

    st.subheader("Key Automated Findings")
    for item in bundle["findings"]:
        st.markdown(
            f"""
            <div class="finding-card">
                <div class="finding-cat">{item['category']}</div>
                <strong>{item['headline']}</strong><br/>
                <span>{item['supporting_stats']}</span><br/>
                <small><em>Interpretation:</em> {item['interpretation']} | <em>Limitation:</em> {item['limitation']}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.subheader("Raw Dataset Preview (First 10 Rows)")
    st.dataframe(raw.head(10), use_container_width=True)


# ==================== 2. DATA QUALITY ====================
elif page == "Data Quality":
    st.header("Data Quality & Preprocessing")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Raw Dimensions", f"{quality['raw_shape'][0]} × {quality['raw_shape'][1]}")
    c2.metric("Missing Values (Raw)", quality["total_missing_raw"])
    c3.metric("Duplicates Removed", quality["duplicates_found"])
    c4.metric("Rows with IQR Outliers", quality["rows_with_any_outlier"])

    st.subheader("Before vs After Cleaning")
    comp_df = pd.DataFrame(
        {
            "Metric": ["Row Count", "Column Count", "Missing Values", "Duplicate Rows"],
            "Raw Dataset": [
                quality["raw_shape"][0],
                quality["raw_shape"][1],
                quality["total_missing_raw"],
                quality["duplicates_found"],
            ],
            "Cleaned Dataset": [
                quality["cleaned_shape"][0],
                quality["cleaned_shape"][1],
                quality["total_missing_cleaned"],
                0,
            ],
        }
    )
    st.dataframe(comp_df, hide_index=True, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Column Schema & Missingness")
        schema_df = pd.DataFrame(
            {
                "Raw Dtype": raw.dtypes.astype(str),
                "Missing Count": raw.isnull().sum(),
                "Cleaned Dtype": df[raw.columns].dtypes.astype(str),
            }
        )
        st.dataframe(schema_df, use_container_width=True)

    with col2:
        st.subheader("Missing Values by Column (Raw)")
        if quality["missing_by_column"]:
            miss_s = pd.Series(quality["missing_by_column"]).sort_values(ascending=False)
            fig, ax = plt.subplots(figsize=(5.5, 3.8))
            bars = ax.bar(miss_s.index, miss_s.values, color=CORAL, edgecolor="white", width=0.45)
            for b in bars:
                ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.1, f"{int(b.get_height())}", ha="center")
            ax.set_title("Missing Values Imputed by Mode", fontweight="bold", color=NAVY)
            ax.set_xlabel("Column")
            ax.set_ylabel("Missing Count")
            ax.set_ylim(0, miss_s.max() + 1)
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            fig.tight_layout()
            render_fig(fig)
            st.caption("Imputation used column modes: `ca` → 0, `thal` → 3.")
        else:
            st.success("No missing values detected.")

    st.subheader("Outlier Detection (1.5 × IQR Method)")
    st.dataframe(quality["outlier_summary"], use_container_width=True)
    st.info(
        "Outliers are preserved in the cleaned dataset because they represent valid clinical measurements "
        "(e.g., elevated cholesterol or blood pressure) rather than data entry errors."
    )

    st.download_button(
        "Download Cleaned Dataset (CSV)",
        df.to_csv(index=False),
        "cleaned_heart_data.csv",
        "text/csv",
    )


# ==================== 3. EXPLORATORY ANALYSIS ====================
elif page == "Exploratory Analysis":
    st.header("Exploratory Data Analysis")

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Numerical Distributions",
            "Categorical & Target",
            "Disease Comparisons",
            "Relationships & Boxplots",
        ]
    )

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            render_fig(plot_numeric_histogram(df, "age", color=PLUM))
            render_fig(plot_numeric_histogram(df, "trestbps", color=CORAL))
        with c2:
            render_fig(plot_numeric_histogram(df, "chol", color=SLATE))
            render_fig(plot_numeric_histogram(df, "thalach", color=TEAL))
        render_fig(plot_numeric_histogram(df, "oldpeak", color=NAVY))

    with tab2:
        c1, c2 = st.columns(2)
        with c1:
            render_fig(plot_gender_distribution(df))
            render_fig(plot_chest_pain_distribution(df))
        with c2:
            render_fig(plot_disease_status_distribution(df))
            render_fig(plot_target_categories(df))

    with tab3:
        c1, c2 = st.columns(2)
        with c1:
            render_fig(
                plot_grouped_bar_vs_disease(
                    df, "age_group", "Age Group vs Heart Disease", "Age Group"
                )
            )
            render_fig(
                plot_grouped_bar_vs_disease(
                    df, "cp_label", "Chest Pain Type vs Heart Disease", "Chest Pain Type", rotation=15
                )
            )
        with c2:
            render_fig(
                plot_grouped_bar_vs_disease(
                    df, "sex_name", "Gender vs Heart Disease", "Sex"
                )
            )
            render_fig(
                plot_grouped_bar_vs_disease(
                    df, "thal_label", "Thalassemia vs Heart Disease", "Thalassemia Type", rotation=10
                )
            )

    with tab4:
        c1, c2 = st.columns(2)
        with c1:
            render_fig(
                plot_scatter_by_status(
                    df, "age", "thalach", "Age vs Maximum Heart Rate", "Age (years)", "Max Heart Rate (bpm)"
                )
            )
        with c2:
            render_fig(
                plot_scatter_by_status(
                    df, "age", "chol", "Cholesterol vs Age", "Age (years)", "Serum Cholesterol (mg/dl)"
                )
            )
        render_fig(plot_numeric_boxplots(df))


# ==================== 4. STATISTICAL INSIGHTS ====================
elif page == "Statistical Insights":
    st.header("Statistical Analysis & Hypothesis Testing")

    st.subheader("1. Descriptive Statistics (Numerical Features)")
    st.dataframe(bundle["desc_stats"], use_container_width=True)

    st.subheader("2. Group Comparison (No Disease vs Disease)")
    st.dataframe(bundle["group_comp"], use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("3. Correlation with Disease (Binary)")
        st.dataframe(bundle["corr_cov"]["target_corr"].round(4), use_container_width=True)
    with c2:
        st.subheader("4. Covariance Matrix (Numerical Features)")
        st.dataframe(bundle["corr_cov"]["cov_matrix"].round(2), use_container_width=True)

    st.subheader("5. Numerical Correlation Heatmap")
    render_fig(plot_correlation_heatmap(bundle["corr_cov"]["corr_matrix"]))

    st.subheader("6. Inferential Statistics — Numerical Group Tests")
    st.caption(
        "Shapiro–Wilk normality checks guide method selection: Mann–Whitney U is used when either group "
        "departs from normality (p < 0.05). Statistical significance does not imply clinical causation."
    )
    st.dataframe(bundle["num_tests"], use_container_width=True)

    st.subheader("7. Inferential Statistics — Categorical Chi-Square Tests")
    st.dataframe(bundle["cat_tests"], use_container_width=True)

    st.subheader("8. Interactive Grouped Analysis")
    gc1, gc2 = st.columns(2)
    with gc1:
        group_col = st.selectbox("Group by", ["sex_name", "cp_label", "age_group", "target", "status"])
    with gc2:
        val_col = st.selectbox("Numerical Feature", NUMERIC_COLUMNS)
    st.dataframe(compute_grouped_summary(df, group_col, val_col), use_container_width=True)

    st.subheader("9. Cross-Tabulations")
    ct1, ct2 = st.columns(2)
    with ct1:
        st.write("**Gender vs Disease Status**")
        st.dataframe(pd.crosstab(df["sex_name"], df["status"], margins=True), use_container_width=True)
    with ct2:
        st.write("**Age Group vs Disease Status**")
        st.dataframe(pd.crosstab(df["age_group"], df["status"], margins=True), use_container_width=True)


# ==================== 5. PATIENT EXPLORER ====================
elif page == "Patient Explorer":
    st.header("Interactive Patient Explorer")

    low, high = int(df["age"].min()), int(df["age"].max())
    ages = st.sidebar.slider("Age Range", low, high, (low, high))
    gender = st.sidebar.selectbox("Gender", ["All", "Female", "Male"])
    status = st.sidebar.selectbox("Disease Status", ["All", "Disease", "No Disease"])
    target = st.sidebar.selectbox("Target Category", ["All", 0, 1, 2, 3, 4])

    filtered = df[df["age"].between(*ages)]
    if gender != "All":
        filtered = filtered[filtered["sex_name"] == gender]
    if status != "All":
        filtered = filtered[filtered["status"] == status]
    if target != "All":
        filtered = filtered[filtered["target"] == target]

    if filtered.empty:
        st.warning("No patient records match the selected filters. Adjust the sidebar filters to view results.")
    else:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Matching Patients", len(filtered))
        c2.metric("Disease Count", int((filtered["target_binary"] == 1).sum()))
        c3.metric("Avg Cholesterol", f"{filtered['chol'].mean():.1f} mg/dl")
        c4.metric("Avg Max Heart Rate", f"{filtered['thalach'].mean():.1f} bpm")

        st.dataframe(filtered, use_container_width=True)

        col1, col2 = st.columns(2)
        with col1:
            render_fig(plot_numeric_histogram(filtered, "age", color=PLUM))
        with col2:
            render_fig(plot_target_categories(filtered))

        render_fig(
            plot_scatter_by_status(
                filtered, "age", "chol", "Cholesterol vs Age (Filtered)", "Age (years)", "Cholesterol (mg/dl)"
            )
        )

        st.subheader("Filtered Statistical Summary")
        st.dataframe(filtered[NUMERIC_COLUMNS].describe().T.round(2), use_container_width=True)

        st.download_button(
            "Download Filtered Data (CSV)",
            filtered.to_csv(index=False),
            "filtered_heart_data.csv",
            "text/csv",
        )


# ==================== 6. ABOUT THE PROJECT ====================
elif page == "About the Project":
    st.header("About HeartScope")
    st.markdown(
        """
        ### Project Objective
        **HeartScope** is an academic data analytics platform built for the Cleveland Heart Disease dataset
        to demonstrate end-to-end data cleaning, descriptive & inferential statistics, exploratory visualization,
        and interactive dashboard engineering.

        ### Dataset Summary
        - **Records**: 303 patient observations across 14 clinical and demographic attributes.
        - **Target**: Original 5-category severity (`0` = No Disease, `1–4` = Disease) preserved alongside a derived binary indicator (`target_binary`).

        ### Methodology
        `Raw CSV` → `Schema & Domain Validation + Mode Imputation` → `Descriptive & Inferential Statistics` → `Visualizations & Dynamic Insights` → `Streamlit Dashboard`

        ### Limitations & Disclaimer
        - Cross-sectional observational data (`N = 303`, 68.0% male) cannot establish causation.
        - This platform is strictly for educational data analysis and must **not** be used for medical diagnosis or clinical recommendations.
        - Predictive machine learning modeling is documented as future scope.

        ### Technology Stack
        - **Language**: Python 3.15
        - **Data & Statistics**: Pandas, NumPy, SciPy
        - **Visualization & UI**: Matplotlib, Streamlit
        - **Testing**: Pytest / Unittest
        """
    )
