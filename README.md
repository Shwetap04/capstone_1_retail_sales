# capstone_1_retail_sales
# Project 1 — Retail Sales Analytics & Data Engineering

## Business scenario
An expanding retail business wants a reliable view of sales, customers, products and store performance. Your job is to build a small, reproducible analytics pipeline from raw CSVs to trusted KPIs.

## Tools and platform constraints
Python and SQL are required. Implement the warehouse in Snowflake Free Trial and/or Databricks. Use Cortex or Genie only if available; Copilot is not required.

## Your assignment
Complete the work in the phases below. Use the supplied CSV files as source data. Every CSV contains at least 500 data rows (excluding the header).

### Phase 1 — Understand the data
- Inspect `retail_orders.csv`, `products.csv` and `customers.csv`.
- Identify primary keys, foreign keys, date columns and the grain of each file.
- Draw a simple source-to-target flow.

### Phase 2 — Python
- Read all files with pandas.
- Check nulls, duplicate `order_id`, invalid quantity, negative prices and unmatched product/customer IDs.
- Recalculate `gross_amount` and `net_amount`; do not blindly trust calculated columns.
- Write clean outputs to a new `processed/` directory and print before/after row counts.

### Phase 3 — SQL and warehouse
- Create `RAW`, `STAGING` and `ANALYTICS` schemas in Snowflake, or equivalent databases/schemas in Databricks.
- Load the three CSVs. Create a fact table at one row per order line and dimensions for customer and product.
- Write SQL for monthly revenue, top 10 products, city-wise sales, category contribution, payment mix and repeat customers.
- Add a data quality query that finds orders with missing dimension matches.

### Phase 4 — Analytics and AI
- Build a simple dashboard in your available BI tool (or use SQL result sets if no BI tool is available).
- Ask Snowflake Cortex/Analyst or Databricks Genie questions only if your trial/workspace exposes them. Otherwise document 5 natural-language questions and answer them using SQL.
- Explain three actions the retailer should take based on the results.

### Phase 5 — Git and CI/CD
- Push code, SQL and tests to Git.
- Add tests for row counts, unique order IDs, positive quantity and non-negative net amount.
- Configure GitHub Actions using the supplied workflow; extend it to run your tests on every push.

## Required deliverables
1. Source-to-target mapping and a short solution design.
2. Python scripts/notebook for validation and transformation.
3. SQL DDL, loading, transformation and analytical queries.
4. A curated analytical layer with documented table grain and keys.
5. At least 5 useful KPIs and 3 business recommendations.
6. Git repository with meaningful commits, README and `.gitignore`.
7. CI pipeline that installs dependencies and runs automated tests.
8. Screenshots or exported results demonstrating successful execution.

## Suggested folder structure
```text
capstone_1_retail_sales/
  data/
  notebooks/
  src/
  sql/
  tests/
  .github/workflows/
  README.md
  requirements.txt
```

## Working rules
- Start with the CSV files in `data/`; do not modify the originals.
- Use a separate `staging` and `analytics` schema/database layer.
- Use clear names, comments and simple reusable functions.
- Validate nulls, duplicates, data types, invalid values and referential integrity.
- Do not hardcode credentials. Use environment variables or platform secrets.
- Use the same logical model in Snowflake and Databricks; adapt only platform-specific syntax.
- Do not assume Snowflake Cortex, Databricks Genie or Fabric Copilot is enabled. Complete the core SQL/dashboard work first. Treat AI assistants as optional enhancement.

## Evaluation rubric (100 points)
| Area | Points |
|---|---:|
| Data understanding and source-to-target design | 10 |
| Python ingestion, cleaning and validation | 20 |
| SQL transformations and analytical queries | 20 |
| Snowflake / Databricks implementation | 15 |
| Dashboard, KPIs and business interpretation | 15 |
| Git, tests and CI/CD | 15 |
| Documentation and presentation | 5 |

## Completion checklist
- [ ] All source files loaded successfully
- [ ] Row counts reconciled between source and staging
- [ ] Data quality checks pass
- [ ] Curated tables created
- [ ] KPI queries produce sensible results
- [ ] Automated tests pass locally and in CI
- [ ] README explains how to reproduce the solution
