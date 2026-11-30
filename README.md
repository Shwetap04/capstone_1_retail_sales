# Retail Sales Analytics & Data Engineering

## Table of Contents

- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Project Phases](#project-phases)
  - [Phase 1 - Data Understanding](#phase-1---data-understanding)
  - [Phase 2 - Data Quality & Python Validation](#phase-2---data-quality--python-validation)
  - [Phase 3 - SQL & Data Warehouse](#phase-3---sql--data-warehouse)
  - [Phase 4 - Dashboard & Analytics](#phase-4---dashboard--analytics)
  - [Phase 5 - Git & CI/CD](#phase-5---git--cicd)
- [Data Volume](#data-volume)
- [Data Quality Checks](#data-quality-checks)
- [KPIs](#kpis)
- [Dashboard](#dashboard)
- [Technologies](#technologies)
- [Business Recommendations](#business-recommendations)
- [AI Features](#ai-features)
- [Repository Structure](#repository-structure)

---

# Project Overview

Built an end-to-end retail analytics pipeline using Databricks, Python, SQL, GitHub and GitHub Actions.

The solution follows the Medallion Architecture pattern and delivers a curated analytics layer with business KPIs, dashboard visualizations and AI-powered natural language analytics using Databricks Genie.

---

# Architecture

## Bronze Layer

- customers
- products
- retail_orders

## Silver Layer

- customers_clean
- products_clean
- orders_clean

## Gold Layer

- dim_customer
- dim_product
- fact_sales

---

# Project Phases

## Phase 1 - Data Understanding

### Objective

Analyze the source datasets and identify:

- Primary Keys
- Foreign Keys
- Date Columns
- Table Grain
- Source-to-Target Mapping

### Implementation

Location:

```text
notebooks/01_data_understanding
```

### Outputs

- Source Data Analysis
- Source-to-Target Mapping
- Medallion Architecture Design
- Data Flow Diagram

---

## Phase 2 - Data Quality & Python Validation

### Objective

Validate source data quality before analytics processing.

### Implementation

Location:

```text
notebooks/02_data_quality
```

### Checks Performed

- Null Validation
- Duplicate Validation
- Quantity Validation
- Price Validation
- Referential Integrity Validation
- Revenue Recalculation

### Outputs

- Clean Data Validation Results
- Before/After Record Counts

---

## Phase 3 - SQL & Data Warehouse

### Objective

Build dimensional data model and analytical layer.

### Implementation

Location:

```text
notebooks/03_sql
```

### Tables Created

#### Dimensions

- dim_customer
- dim_product

#### Fact

- fact_sales

### KPI Queries

- Monthly Revenue
- Top Products
- City-wise Sales
- Category Contribution
- Payment Mix
- Repeat Customers

---

## Phase 4 - Dashboard & Analytics

### Objective

Visualize business insights using Databricks Dashboards.

### Implementation

Location:

```text
processed/Dashboard.png
processed/Retail Sales Analytics
```

### Visualizations

- Monthly Revenue Trend
- Top Products by Revenue
- City-wise Sales Performance
- Payment Method Distribution

### Business Insights

- Revenue trends over time
- Geographic sales performance
- Product performance analysis
- Payment behavior analysis

---

## Phase 5 - Git & CI/CD

### Objective

Implement source control, automated testing and CI pipeline.

### Implementation

Workflow File:

```text
.github/workflows/ci.yml
```

Test File:

```text
tests/test_quality.py
```

### CI/CD Features

- Automated Testing
- Dependency Installation
- GitHub Actions
- Push & Pull Request Validation

---

# Data Volume

| Dataset | Records |
|----------|---------:|
| Customers | 700 |
| Products | 600 |
| Orders | 1200 |

---

# Data Quality Checks

- ✅ Null Validation
- ✅ Duplicate Validation
- ✅ Quantity Validation
- ✅ Price Validation
- ✅ Referential Integrity Validation
- ✅ Revenue Recalculation

---

# KPIs

- Monthly Revenue Trend
- Top Products
- City-wise Sales
- Payment Mix
- Category Contribution
- Repeat Customers

---

# Dashboard

Retail Sales Analytics Dashboard

Implemented using Databricks Dashboarding.

Dashboard Components:

- Revenue Trend Analysis
- Product Performance Analysis
- City-wise Revenue Analysis
- Payment Method Distribution

---

# Technologies

- Databricks
- Python
- Pandas
- SQL
- GitHub
- GitHub Actions
- Databricks Dashboards
- Databricks Genie

---

# Business Recommendations

### 1. Focus Marketing on High-Performing Cities

Increase marketing investment and inventory allocation in cities generating the highest revenue.

### 2. Promote Top Revenue Products

Use discounts, bundles and targeted campaigns for top-performing products.

### 3. Improve Customer Retention

Create loyalty programs and personalized promotions for repeat customers.

---

# AI Features

A Databricks Genie Agent named **Retail Sales Assistant** was created to enable natural language analytics.

### Example Questions

- Which month generated the highest revenue?
- What are the top-performing products?
- Which city contributes the most sales?
- What payment methods are most used?
- How many repeat customers exist?

This enables business users to interact with the analytics platform without writing SQL.

---

# Repository Structure

```text
capstone_1_retail_sales
│
├── data
├── notebooks
│   ├── 01_data_understanding
│   ├── 02_data_quality
│   └── 03_sql
│
├── processed
│   ├── Dashboard.png
│   └── Retail Sales Analytics
│
├── src
├── sql
├── tests
│   └── test_quality.py
│
├── .github
│   └── workflows
│       └── ci.yml
│
├── README.md
├── requirements.txt
└── .gitignore
```
