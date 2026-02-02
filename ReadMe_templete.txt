
# Distributed Multi-Model Analytics for E-Commerce Data

**Course:** AUCA Big Data Analytics – Final Project  
**Student:** Umutoni Liliane  
**Date:** January 27, 2026  

---

## Project Overview

This project implements a **distributed multi-model analytics system** for large-scale e-commerce data. It leverages:

- **MongoDB** – document-oriented storage for user profiles, product catalogs, and transactions.  
- **HBase** – wide-column store for time-series session data and product performance metrics.  
- **Apache Spark** – distributed processing for batch analytics, Spark SQL queries, and cross-data integration.

**Objective:** Generate actionable business insights from synthetic e-commerce data by combining the strengths of multiple data models and distributed analytics.  

Key analytical tasks include:

- Product popularity analysis  
- Customer segmentation  
- Revenue analytics  
- Cohort and funnel analysis  
- Product recommendation and affinity analysis  
- Seasonal trend identification  

---

## Repository Structure

| Folder | Description |
|--------|-------------|
| `dataset_generator/` | Python script to generate the synthetic e-commerce dataset (requires `faker` and `pandas`). |
| `mongodb/` | MongoDB schema, data load scripts, and aggregation queries for analytics. |
| `hbase/` | HBase schema, session data load scripts, and sample queries for time-series analysis. |
| `spark/` | Apache Spark applications, including batch processing (`batch_processing/`), Spark SQL queries (`spark_sql/`), and integrated analytics (`integration/`). |
| `visualizations/` | Scripts to generate plots and figures illustrating key findings. |
| `data/raw/` | Raw JSON dataset files (generated locally). |
| `data/processed/spark_outputs/` | Outputs from Spark processing scripts. |
| `report/` | Technical report PDF describing system design, data modeling, analytics, and results. |

> Note: Empty folders contain `.gitkeep` placeholders to preserve structure in GitHub.

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Umutoni-Liliane/Bigdata_Analytics_E-comerce-project.git
cd Bigdata_Analytics_E-comerce-project
````

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

Dependencies include:

* `pandas`
* `faker`
* `pyspark`
* `matplotlib`
* `seaborn`

> Ensure that MongoDB, HBase, and Spark environments are installed and running locally or on Docker.

---

### 3. Generate the Dataset

Run the Python script in `dataset_generator/`:

```bash
python dataset_generator/dataset_generator.py
```

This generates JSON files for:

* Users (`users.json`)
* Products (`products.json`)
* Categories (`categories.json`)
* Sessions (`sessions_*.json`)
* Transactions (`transactions.json`)

---

### 4. Load Data into Databases

#### MongoDB

* Load users, products, and transactions using the scripts in `mongodb/`.
* Sample aggregation queries for analytics (product popularity, revenue, user segmentation) are provided.

#### HBase

* Load session data into HBase using the scripts in `hbase/`.
* Sample queries demonstrate retrieving session data and analyzing product view-to-purchase conversion rates.

---

### 5. Run Apache Spark Analytics

Spark applications are organized as:

* `spark/batch_processing/` – batch jobs for cleaning, normalization, and product recommendation indicators.
* `spark/spark_sql/` – Spark SQL queries for complex analytics.
* `spark/integration/` – integrated workflows combining MongoDB, HBase, and Spark data for queries like CLV, funnel analysis, and seasonal trends.

**Example:** Run a Spark batch job:

```bash
spark-submit spark/batch_processing/data_cleaning.py
```

---

### 6. Generate Visualizations

Visualizations are in `visualizations/`:

```bash
python visualizations/sales_over_time.py
python visualizations/customer_segmentation.py
python visualizations/product_performance.py
```

Generated plots can be embedded in the technical report.

---

## Integrated Analytics Examples

1. **Customer Lifetime Value (CLV) Estimation:**
   Combines user profile data (MongoDB), transaction history (MongoDB), and session engagement metrics (HBase) using Spark.

2. **Product Affinity / Recommendation:**
   Uses transaction data (MongoDB) and session view data (HBase/Spark) to identify frequently bought/viewed products together.

3. **Funnel Conversion Analysis:**
   Tracks user journey from product view → cart addition → purchase using HBase (sessions) and MongoDB (transactions).

4. **Seasonal Trend Identification:**
   Analyzes sales and product views over time to detect seasonal patterns.

---

## Technical Report

The `report/Technical_Report.pdf` includes:

* System architecture diagram (MongoDB, HBase, Spark)
* Data modeling decisions and justification
* Spark processing pipelines
* Integrated analytics workflows
* Key business insights and visualizations
* Scalability considerations
* Limitations and future work

---

## Notes

* All scripts are written in **Python 3**.
* Ensure MongoDB, HBase, and Spark are running before executing scripts.
* The `data/` folder is not fully pushed due to size; run `dataset_generator.py` locally to generate the dataset.
* Use `.gitkeep` placeholders in empty folders for Git tracking.


---

## System Architecture Diagram

```
+----------------+          +----------------+          +----------------+
|    MongoDB     |          |      HBase     |          |     Spark      |
|----------------|          |----------------|          |----------------|
| Users, Products|          | Sessions, Time-|  <------ | Reads data from|
| Transactions   | <------> | series metrics |          | both DBs      |
+----------------+          +----------------+          +----------------+
        |                           |                          |
        | Aggregation Queries        | Session Analysis         | Batch processing,
        | for analytics              |                          | integrated analytics
```

This shows how MongoDB, HBase, and Spark interact for analytics and insights.

