"""Generate the 12-slide academic presentation presentation/HeartScope.pptx."""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

NAVY = RGBColor(0x1B, 0x2A, 0x4A)
TEAL = RGBColor(0x2A, 0x9D, 0x8F)
CORAL = RGBColor(0xE7, 0x6F, 0x51)
DARK_TEXT = RGBColor(0x22, 0x28, 0x31)
MUTED_TEXT = RGBColor(0x55, 0x60, 0x70)
LIGHT_BG = RGBColor(0xF5, 0xF7, 0xFA)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "reports" / "figures"
OUT_PPTX = Path(__file__).resolve().parent / "HeartScope.pptx"


def _add_header(slide, title: str, subtitle: str = "") -> None:
    banner = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(1.05))
    banner.fill.solid()
    banner.fill.fore_color.rgb = NAVY
    banner.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.18), Inches(12.1), Inches(0.75))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = WHITE

    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(12)
        p2.font.color.rgb = RGBColor(0xD0, 0xDC, 0xEA)


def _add_bullets(slide, left: float, top: float, width: float, height: float, items: list[tuple[str, str]], font_size: int = 14) -> None:
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        r1 = p.add_run()
        r1.text = f"• {lead}: " if lead else "• "
        r1.font.bold = True
        r1.font.size = Pt(font_size)
        r1.font.color.rgb = NAVY
        r2 = p.add_run()
        r2.text = body
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = DARK_TEXT


def _add_footer(slide, page_num: int) -> None:
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(12.1), Inches(0.3))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = f"HeartScope | Cleveland Heart Disease Analytics | Slide {page_num} of 12"
    p.font.size = Pt(10)
    p.font.color.rgb = MUTED_TEXT
    p.alignment = PP_ALIGN.RIGHT


def _add_image_if_exists(slide, filename: str, left: float, top: float, width: float) -> None:
    path = FIG_DIR / filename
    if path.exists():
        slide.shapes.add_picture(str(path), Inches(left), Inches(top), width=Inches(width))


def build_deck() -> Path:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # Slide 1 — Title
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()

    accent = s1.shapes.add_shape(1, Inches(0.8), Inches(1.7), Inches(1.4), Inches(0.08))
    accent.fill.solid()
    accent.fill.fore_color.rgb = TEAL
    accent.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.8), Inches(1.95), Inches(11.5), Inches(3.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "HeartScope"
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    p2.text = "Heart Disease Data Analytics and Visualization Platform"
    p2.font.size = Pt(24)
    p2.font.color.rgb = TEAL
    p2.space_after = Pt(16)

    p3 = tf.add_paragraph()
    p3.text = "Turning Cardiovascular Data into Meaningful Insights"
    p3.font.size = Pt(16)
    p3.font.color.rgb = RGBColor(0xDC, 0xE4, 0xF0)

    meta = s1.shapes.add_textbox(Inches(0.8), Inches(5.3), Inches(11.5), Inches(1.5))
    mtf = meta.text_frame
    mtf.word_wrap = True
    for line in [
        "Course Case Study Assignment (26 Nov – 1 Dec Curriculum)",
        "Team Members: Peddu Sreekanth Reddy & Team (Update Roll Numbers & Institution)",
        "Repository: github.com/peddusreekanthreddy7/SIC_PROJECT_1",
    ]:
        mp = mtf.add_paragraph()
        mp.text = line
        mp.font.size = Pt(13)
        mp.font.color.rgb = RGBColor(0xC5, 0xD1, 0xE0)

    # Slide 2 — Problem Statement
    s2 = prs.slides.add_slide(blank)
    _add_header(s2, "Problem Statement & Objectives", "Motivation and analytical goals")
    _add_bullets(
        s2, 0.7, 1.45, 11.8, 5.2,
        [
            ("Problem", "Raw clinical cardiovascular tables contain missing values, mixed numeric/categorical encodings, and subtle subgroup patterns that are hard to interpret manually."),
            ("Motivation", "Apply course concepts—data cleaning, descriptive & inferential statistics, visualization, and interactive dashboards—to a real clinical dataset."),
            ("Objective 1", "Build a reproducible preprocessing pipeline preserving raw records and original 5-level severity categories (0–4)."),
            ("Objective 2", "Quantify group differences and feature associations using rigorous statistical tests and effect sizes."),
            ("Objective 3", "Deliver an interactive Streamlit analytics platform (HeartScope) for transparent, non-diagnostic data exploration."),
        ],
        font_size=16,
    )
    _add_footer(s2, 2)

    # Slide 3 — Dataset Overview
    s3 = prs.slides.add_slide(blank)
    _add_header(s3, "Dataset Overview", "Cleveland Heart Disease Dataset (303 records × 14 columns)")
    _add_bullets(
        s3, 0.7, 1.45, 6.2, 5.2,
        [
            ("Dimensions", "303 patient observations, 14 attributes (5 numerical, 8 categorical, 1 target)."),
            ("Numerical Features", "age (29–77), trestbps (94–200 mm Hg), chol (126–564 mg/dl), thalach (71–202 bpm), oldpeak (0.0–6.2)."),
            ("Categorical Features", "sex, cp, fbs, restecg, exang, slope, ca (0–3), thal (3, 6, 7)."),
            ("Target Distribution", "164 No Disease (54.1%) vs 139 Disease (45.9% across severity levels 1–4)."),
        ],
        font_size=15,
    )
    _add_image_if_exists(s3, "03_disease_status_distribution.png", 7.2, 1.5, 5.5)
    _add_footer(s3, 3)

    # Slide 4 — Data Processing
    s4 = prs.slides.add_slide(blank)
    _add_header(s4, "Data Processing & Quality Engineering", "Reproducible cleaning pipeline in src/preprocessing.py")
    _add_bullets(
        s4, 0.7, 1.45, 6.2, 5.2,
        [
            ("Raw Preservation", "Original CSV preserved intact; all cleaning runs in memory."),
            ("Missing Values", "6 missing values found (ca: 4, thal: 2) across 6 rows; imputed using column modes (ca → 0, thal → 3)."),
            ("Duplicates & Schema", "0 duplicate rows found; 100% of categorical codes and physiological bounds validated."),
            ("Outlier Handling", "1.5 × IQR detected 20 readings across 19 rows (trestbps: 9, chol: 5, oldpeak: 5, thalach: 1); preserved as valid clinical extremes."),
            ("Feature Engineering", "Added target_binary (0/1) and readable labels while preserving original target (0–4)."),
        ],
        font_size=14,
    )
    _add_image_if_exists(s4, "13_numeric_boxplots.png", 7.1, 2.0, 5.8)
    _add_footer(s4, 4)

    # Slide 5 — Exploratory Data Analysis
    s5 = prs.slides.add_slide(blank)
    _add_header(s5, "Exploratory Data Analysis", "Age group and chest pain patterns")
    _add_image_if_exists(s5, "05_age_group_vs_disease.png", 0.6, 1.4, 5.9)
    _add_image_if_exists(s5, "09_chest_pain_distribution.png", 6.8, 1.4, 5.9)
    _add_bullets(
        s5, 0.7, 5.35, 11.8, 1.5,
        [
            ("Observation", "Disease proportion rises from 28.6% (30–39) to 60.5% (60–69); Asymptomatic chest pain (n=144) shows a 72.9% disease rate."),
        ],
        font_size=14,
    )
    _add_footer(s5, 5)

    # Slide 6 — Statistical Analysis
    s6 = prs.slides.add_slide(blank)
    _add_header(s6, "Statistical Analysis", "Descriptive metrics and non-parametric hypothesis testing")
    table_shape = s6.shapes.add_table(6, 6, Inches(0.6), Inches(1.45), Inches(12.1), Inches(3.2))
    t = table_shape.table
    headers = ["Feature", "No Disease Mean (Med)", "Disease Mean (Med)", "Mann-Whitney p", "Effect Size (r_rb)", "Corr (r)"]
    rows_data = [
        ["age", "52.59 (52.0)", "56.63 (58.0)", "3.92e-05", "-0.274", "+0.223"],
        ["trestbps", "129.25 (130.0)", "134.57 (130.0)", "2.60e-02", "-0.148", "+0.151"],
        ["chol", "242.64 (234.5)", "251.47 (249.0)", "3.54e-02", "-0.140", "+0.085"],
        ["thalach", "158.38 (161.0)", "139.26 (142.0)", "1.86e-13", "+0.491", "-0.417"],
        ["oldpeak", "0.59 (0.2)", "1.57 (1.4)", "6.81e-13", "-0.470", "+0.425"],
    ]
    for j, h in enumerate(headers):
        cell = t.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.text = h
        cell.text_frame.paragraphs[0].font.size = Pt(12)
        cell.text_frame.paragraphs[0].font.bold = True
        cell.text_frame.paragraphs[0].font.color.rgb = WHITE
    for i, row in enumerate(rows_data, start=1):
        for j, val in enumerate(row):
            cell = t.cell(i, j)
            cell.text = val
            cell.text_frame.paragraphs[0].font.size = Pt(12)
            cell.text_frame.paragraphs[0].font.color.rgb = DARK_TEXT

    _add_bullets(
        s6, 0.7, 4.95, 11.8, 1.8,
        [
            ("Method Justification", "Shapiro-Wilk tests showed non-normality in at least one group per feature, motivating Mann-Whitney U alongside Welch's t-test."),
            ("Categorical Chi-Square", "Strongest associations: thal (V=0.522, p=1.11e-18), cp (V=0.520), ca (V=0.490), exang (V=0.425). fbs was non-significant (p=0.781)."),
        ],
        font_size=13,
    )
    _add_footer(s6, 6)

    # Slide 7 — Important Findings
    s7 = prs.slides.add_slide(blank)
    _add_header(s7, "Key Analytical Findings", "Data-driven insights from computed metrics")
    _add_bullets(
        s7, 0.7, 1.45, 6.2, 5.2,
        [
            ("Exercise Markers Lead", "oldpeak (r = +0.425) and thalach (r = -0.417) show the strongest continuous associations with disease status."),
            ("Cholesterol Nuance", "Mean cholesterol differs modestly (251.5 vs 242.6 mg/dl); Welch t-test is non-significant (p = 0.137) while Mann-Whitney U is p = 0.035."),
            ("Gender Disparity", "Male patients (68.0% of cohort) have a 55.3% disease rate vs 25.8% for females (Chi-square p = 2.67e-06)."),
            ("Age Trend", "Disease rate peaks at 60.5% in ages 60–69."),
        ],
        font_size=14,
    )
    _add_image_if_exists(s7, "14_correlation_heatmap.png", 7.1, 1.45, 5.6)
    _add_footer(s7, 7)

    # Slide 8 — Visualization Insights
    s8 = prs.slides.add_slide(blank)
    _add_header(s8, "Visualization Insights", "Bivariate and demographic relationships")
    _add_image_if_exists(s8, "11_age_vs_thalach.png", 0.6, 1.45, 5.9)
    _add_image_if_exists(s8, "10_gender_vs_disease.png", 6.8, 1.45, 5.9)
    _add_bullets(
        s8, 0.7, 5.4, 11.8, 1.4,
        [
            ("Key Takeaway", "Age and maximum heart rate correlate negatively (r = -0.394), and disease records cluster at lower thalach values across age bands."),
        ],
        font_size=14,
    )
    _add_footer(s8, 8)

    # Slide 9 — Streamlit Dashboard
    s9 = prs.slides.add_slide(blank)
    _add_header(s9, "HeartScope Streamlit Dashboard", "Six interactive pages for end-to-end exploration")
    _add_bullets(
        s9, 0.7, 1.45, 6.2, 5.2,
        [
            ("Overview", "Executive KPIs, target distributions, dynamic findings cards, raw preview."),
            ("Data Quality", "Before/after comparison, missingness chart, IQR outlier table, CSV download."),
            ("Exploratory Analysis", "Tabbed view of 14+ labeled charts across numerical, categorical, and bivariate views."),
            ("Statistical Insights", "Descriptive table, correlation/covariance, hypothesis tests, interactive group-by."),
            ("Patient Explorer", "Multi-filter sidebar (age, gender, status, target 0–4), empty-state guard, CSV export."),
            ("About the Project", "Methodology, limitations, tech stack, and educational disclaimer."),
        ],
        font_size=14,
    )
    _add_image_if_exists(s9, "04_target_categories.png", 7.2, 1.6, 5.5)
    _add_footer(s9, 9)

    # Slide 10 — Methodology & Technical Architecture
    s10 = prs.slides.add_slide(blank)
    _add_header(s10, "Methodology & Technical Architecture", "Modular pipeline from raw CSV to interactive UI")
    steps = [
        ("1. Raw Dataset", "data/heart_cleveland...\n303 rows × 14 cols"),
        ("2. Preprocessing", "src/preprocessing.py\nValidation & Mode Impute"),
        ("3. Statistics", "src/statistics.py\nDescriptive & Inferential"),
        ("4. Visualizations", "src/visualizations.py\n14+ Labeled Charts"),
        ("5. Dashboard", "app.py (Streamlit)\n6 Interactive Pages"),
    ]
    for idx, (st_title, st_body) in enumerate(steps):
        left = 0.55 + idx * 2.5
        box = s10.shapes.add_shape(1, Inches(left), Inches(2.2), Inches(2.2), Inches(1.8))
        box.fill.solid()
        box.fill.fore_color.rgb = TEAL if idx in (1, 4) else NAVY
        box.line.fill.background()
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = st_title
        p.font.bold = True
        p.font.size = Pt(15)
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
        p2 = tf.add_paragraph()
        p2.text = st_body
        p2.font.size = Pt(12)
        p2.font.color.rgb = WHITE
        p2.alignment = PP_ALIGN.CENTER

    _add_bullets(
        s10, 0.7, 4.5, 11.8, 2.0,
        [
            ("Engineering Quality", "Separation of concerns across src/ modules, Streamlit @st.cache_data caching, and 10 automated unit tests in tests/."),
        ],
        font_size=14,
    )
    _add_footer(s10, 10)

    # Slide 11 — Individual Contributions
    s11 = prs.slides.add_slide(blank)
    _add_header(s11, "Individual Contributions", "Aligned with repository modules and commit ownership")
    _add_bullets(
        s11, 0.7, 1.5, 11.8, 5.0,
        [
            ("Peddu Sreekanth Reddy (@peddusreekanthreddy7)", "Project architecture, Streamlit dashboard integration (app.py), repository setup, and final validation."),
            ("Data Engineering Module (src/preprocessing.py)", "Schema/domain validation, mode imputation, IQR outlier detection, and data quality reporting."),
            ("EDA & Visualization Module (src/visualizations.py, notebooks/)", "14+ annotated Matplotlib charts, Jupyter EDA notebook, and EDA findings report."),
            ("Statistical & Insights Module (src/statistics.py, src/insights.py)", "Descriptive statistics, Shapiro-Wilk, Mann-Whitney U, Welch t-test, Chi-square, and dynamic insights engine."),
            ("Note for Submission", "Each team member should push authentic commits from their own GitHub account matching their assigned module."),
        ],
        font_size=15,
    )
    _add_footer(s11, 11)

    # Slide 12 — Conclusion & Future Scope
    s12 = prs.slides.add_slide(blank)
    _add_header(s12, "Conclusion, Limitations & Future Scope", "Summary of outcomes and next steps")
    _add_bullets(
        s12, 0.7, 1.45, 11.8, 5.2,
        [
            ("Accomplished", "Transformed a single-file prototype into a modular, tested, documented analytics platform with 6 dashboard pages and 14+ visualizations."),
            ("Key Observations", "Exercise-test indicators (thalach, oldpeak) and categorical features (thal, cp, ca) show the strongest statistical associations with heart disease."),
            ("Limitations", "Small cross-sectional sample (N=303), male over-representation (68.0%), and observational design (no causal or clinical diagnostic claims)."),
            ("Future Scope", "Controlled predictive modeling (Logistic Regression, Decision Tree, Random Forest with stratified CV) and multi-cohort external validation."),
        ],
        font_size=15,
    )
    _add_footer(s12, 12)

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    return OUT_PPTX


if __name__ == "__main__":
    path = build_deck()
    print("SAVED PPTX:", path)
