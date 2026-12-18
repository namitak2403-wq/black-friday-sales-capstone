<div align="center">

# 🛍️ Black Friday Sales Analytics & Strategy — Capstone Project

**End-to-End Retail Analytics Pipeline: Excel Hygiene · MySQL Data Warehouse · Python EDA & Inferential Statistics · Power BI Executive Dashboards**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](notebooks/black_friday_eda_and_stats.ipynb)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=flat-square&logo=mysql&logoColor=white)](sql/black_friday_pipeline.sql)
[![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-F2C811?style=flat-square&logo=powerbi&logoColor=black)](dashboard/Black_Friday_Sales_Dashboard.pbix)
[![Excel](https://img.shields.io/badge/Microsoft%20Excel-Data%20Audit-217346?style=flat-square&logo=microsoftexcel&logoColor=white)](data/Cleaned_Black_Friday_Data_Audit.xlsx)
[![Portfolio](https://img.shields.io/badge/Back%20to%20Profile-namitak2403--wq-181717?style=flat-square&logo=github)](https://github.com/namitak2403-wq)

</div>

---

## 📌 Project Overview

An end-to-end retail business intelligence capstone analyzing **550,068 Black Friday transactions** across **5,891 unique customers** and **3,631 product SKUs** generating **₹5,095.81 Million** in gross sales (average transaction value **₹9,263.97**). The workflow connects data auditing in **Excel**, relational schema engineering and analytical views in **MySQL**, statistical modeling and feature engineering in **Python**, and interactive leadership reporting in **Power BI**.

```mermaid
flowchart LR
    A["1. Raw CSV<br/>(550,068 Rows)"] --> B["2. Excel Hygiene<br/>Data Quality Log & Imputation"]
    B --> C["3. MySQL Warehouse<br/>Constraints, Views & Bulk Load"]
    C --> D["4. Python EDA & Stats<br/>CLV, Welch T-Test, ANOVA"]
    D --> E["5. Power BI & Reporting<br/>Executive & Marketing Dashboards"]
```

---

## 📊 Key Metrics & Findings

| Metric / Segment | Observed Value | Business Significance |
| :--- | :--- | :--- |
| **Total Transactions** | `550,068` orders | Full transactional dataset across 12 attributes |
| **Gross Revenue & AOV** | `₹5,095.81M` (`₹9,263.97` avg) | High-volume holiday purchasing baseline |
| **Gender Revenue Share** | Male `76.72%` (`₹3,910M`) | Male avg spend `₹9,437` vs Female `₹8,734` ($p < 0.0001$) |
| **Top Age Cohort** | `26–35` (`39.87%` share, `₹2,032M`) | Core volume segment; `50+` achieves highest AOV (`₹9,534`) |
| **City Tier Performance** | City B `41.52%` (`₹2,115.53M`) | City B leads volume; **City C leads AOV at `₹9,719.92`** (vs City A `₹8,911.94`) |
| **Top Product Categories** | Categories `1`, `5`, `8` (`72.73%`) | Category 1 drives `37.48%` (`₹1,910M`); Categories 2 & 3 missing in >30% of baskets |
| **VIP Customer Cohort** | Top 10% (`₹851,842` reported threshold / `₹3.12M` mean cohort spend) | Multi-category buyers (>4 categories) spend `3.2x` more over lifetime |

### Inferential Statistics Summary (`scipy.stats`)

| Hypothesis Test | Method | Test Statistic | p-value | Decision ($\alpha = 0.05$) |
| :--- | :--- | :--- | :--- | :--- |
| **Gender vs Purchase** | Welch's Two-Sample T-Test | $t = 46.3582$ | $p < 0.0001$ | **Reject $H_0$** — Significant spend difference (`+₹703` higher for male orders) |
| **Marital Status vs Purchase** | Welch's Two-Sample T-Test | $t = 0.3438$ | $p = 0.7310$ | **Fail to Reject $H_0$** — Single (`₹9,265`) and Married (`₹9,261`) spend similarly |
| **Age Groups vs Purchase** | One-Way ANOVA | $F = 40.5758$ | $p = 1.05 \times 10^{-49}$ | **Reject $H_0$** — Significant spend variance across age brackets |
| **City Tier vs Purchase** | One-Way ANOVA | $F = 1130.7460$ | $p < 0.0001$ | **Reject $H_0$** — Strong regional AOV variation across Cities A, B, and C |

---

## 📈 Visual Insights

<p align="center">
  <img src="assets/01_avg_spend_city_gender.png" alt="Average Spending by City Category and Gender" width="48%" />
  <img src="assets/02_top_product_categories.png" alt="Top 10 Product Category 1 by Total Sales Volume" width="48%" />
</p>
<p align="center">
  <img src="assets/04_correlation_heatmap.png" alt="Correlation Matrix of Engineered Features" width="48%" />
  <img src="assets/05_category_penetration.png" alt="Checkout Multiplicity: Single vs Multi-Category Basket Rates" width="48%" />
</p>
<p align="center">
  <img src="assets/03_purchase_boxplots_demographics.png" alt="Purchase Distribution across Age, City Category, and Marital Status" width="96%" />
</p>

---

## 💡 Strategic Recommendations

1. **VIP Loyalty Tier ("Black Friday Elite"):** Target the top 10% customer cohort (`₹851,842`+ lifetime spend tier) with early holiday access and double points on high-margin categories.
2. **Checkout Cross-Sell Bundling:** Pair Product Category 1 checkouts with discounted Category 2, 3, 5, and 8 add-ons to convert single-category baskets (`>30%` unutilized secondary categories) into multi-category buyers.
3. **City-Tailored Pricing & Merchandising:** Focus on premium upsells in **City C** (highest AOV `₹9,719.92`), introduce spend-threshold incentives in **City A** (`₹8,911.94` AOV), and launch targeted campaigns to grow the underpenetrated female shopper segment.

---

## 🗂️ Repository Structure

```text
black-friday-sales-capstone/
├── assets/                          # Generated EDA & statistical charts
├── dashboard/
│   └── Black_Friday_Sales_Dashboard.pbix   # Power BI report (Executive & Marketing views)
├── data/
│   ├── Cleaned_Black_Friday_Data.csv       # 550,068 cleaned transaction records
│   └── Cleaned_Black_Friday_Data_Audit.xlsx# Excel dataset + Data Quality Log sheet
├── notebooks/
│   └── black_friday_eda_and_stats.ipynb    # SQLAlchemy pipeline, feature engineering & hypothesis tests
├── presentations/
│   ├── Project_Planning_Blueprint.pptx     # Step 1 Planning & Architecture deck (10 slides)
│   └── Capstone_Presentation.pptx          # Final Capstone defense presentation (16 slides)
├── reports/
│   └── Executive_Report.docx               # 2-page executive summary & 90-day roadmap
├── sql/
│   └── black_friday_pipeline.sql           # MySQL DDL, bulk LOAD DATA INFILE, sanity checks & views
├── src/
│   └── generate_visuals.py                 # Standalone CSV runner regenerating charts & stats
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run & Explore

### Option 1: Standalone Python Charts & Stats (No Database Required)
```bash
pip install -r requirements.txt
python src/generate_visuals.py
```

### Option 2: Full MySQL → Python Pipeline
1. Execute [`sql/black_friday_pipeline.sql`](sql/black_friday_pipeline.sql) in MySQL 8.0 after placing `data/Cleaned_Black_Friday_Data.csv` in your MySQL `secure_file_priv` uploads folder.
2. Open [`notebooks/black_friday_eda_and_stats.ipynb`](notebooks/black_friday_eda_and_stats.ipynb) in Jupyter and enter your MySQL credentials when prompted.

### Option 3: Interactive Dashboard & Executive Deliverables
- Open [`dashboard/Black_Friday_Sales_Dashboard.pbix`](dashboard/Black_Friday_Sales_Dashboard.pbix) in **Power BI Desktop** (`Executive Dashboard` & `Marketing Dashboard` pages).
- Review [`reports/Executive_Report.docx`](reports/Executive_Report.docx) and [`presentations/Capstone_Presentation.pptx`](presentations/Capstone_Presentation.pptx).

---

<div align="center">
  <b>Author:</b> <a href="https://github.com/namitak2403-wq">Namita Kumari</a> · Data Analyst (Fresher) | SQL · Python · Excel · Power BI · Tableau · Gen AI for BI
</div>
