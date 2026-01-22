# 🚀 Nexus Oracle: Global Market Intelligence & HR Automation

Nexus Oracle is a sophisticated Data Engineering pipeline designed to solve a critical business problem: the lack of localized, real-time intelligence for global talent acquisition. This system replaces manual market research with an automated workflow that scrapes, analyzes, and synthesizes market data into executive-ready insights.

## 🎯 The Business Case
Traditional salary surveys are often outdated the moment they are published. Nexus Oracle provides a "Live Pulse" of the market by:
* **Benchmarking across borders:** Comparing compensation in the USA, UK, UAE, Canada, and Germany using a standardized USD model.
* **Quantifying Skill Scarcity:** Using NLP to determine which regions have the highest demand for specific technical stacks vs. leadership roles.
* **Automating Financial Planning:** Helping HR departments set realistic budgets for international expansion.

---

## ⚙️ Technical Architecture

### 1. Data Ingestion (The Scraper)
* **Engine:** Python `requests` utilizing the JSearch API.
* **Scope:** Parallelized search logic covering 5 strategic roles across 5 global markets.
* **Resilience:** Implements rate-limiting and a "Self-Healing" logic that detects empty regional datasets to prevent pipeline crashes.

### 2. NLP Competency Mapping (The Brain)
The pipeline scans raw, unstructured job descriptions to extract binary feature vectors. It categorizes "Market Readiness" into three pillars:
* **Methodologies:** Agile, Scrum, Lean Six Sigma.
* **Tech Stack:** ERP, SQL, Python, Oracle, SAP.
* **Leadership:** Strategic Management, People Leading, Headship.

### 3. Financial Synthesis (The Modeler)
Since most job postings lack transparent salary data, Nexus Oracle applies a proprietary Salary Synthesis Model:

> **Salary_Mid = (Base_Anchor × Country_Coefficient) × Seniority_Multiplier**

This ensures that the "Level 3 Executive" in Germany is accurately compared to their counterpart in the UAE.

### 4. Interactive BI (The Dashboard)
The final output is a standalone Plotly-powered HTML Dashboard. It allows stakeholders to interact with four key data views:
* **Global Benchmarks:** Average pay per country.
* **Talent Density:** Heatmap of where specific skills are concentrated.
* **Seniority Box Plots:** Visualizing pay ranges and outliers.
* **Skill ROI:** Scatter plot correlating complexity (total skills) to pay.

---

## 📂 Data Lineage & Deliverables
The project maintains clear data transparency through every stage of the pipeline:
* **1_raw_data.csv:** The "Source of Truth"—unprocessed API output.
* **2_enriched_matrix.csv:** The NLP output containing binary skill flags.
* **3_final_salary_report.csv:** The final dataset with synthesized financial values.
* **4_Oracle_Interactive_Dashboard.html:** The interactive visual layer (Viewable in any browser).

---

## 🚀 Installation & Usage

### 1. Clone the Repo
```bash
git clone [https://github.com/your-username/nexus-oracle.git](https://github.com/your-username/nexus-oracle.git)
