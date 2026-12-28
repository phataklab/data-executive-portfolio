# Modern Data Warehouse (dbt + Medallion + CI)

A production-shaped data warehouse: immutable raw layer, tested curated layer, decision-ready marts, SCD2 snapshot, and a CI pipeline that **will not publish a broken model**.

This is the repo a data platform team would actually run. It builds end-to-end in CI against seeded demo data (see `.github/workflows/dbt-ci.yml`).

## Architecture (in one line)

**ELT, not ETL.** Load raw (bronze), transform in the warehouse with dbt (silver → gold), test every step, publish only when quality gates pass. See [architecture](<architecture/medallion-architecture.md>) for the design rationale.

```
Sources (CRM, ERP, …)
   └── Bronze   raw, immutable, all history        (views/tables, no transformation)
       └── Silver  stg_*  cleaned + conformed      (views — cheap to rebuild)
           └── int_*  conformed joins              (CTEs — never materialized)
               └── Gold  marts + snapshots         (tables — decision-ready, quality-gated)
                   └── BI / APIs / models
```

## The Revenue Example

CRM `customers` + ERP `orders` / `order_items` / `products` flow into:

- `stg_customers`, `stg_orders`, `stg_order_items`, `stg_products` — normalization (typing, casing, null-safety, derived fields)
- `int_order_lines` — conformed line-level fact (joins orders × items × products × golden customer, cancels excluded)
- `mart_monthly_revenue` — the board's revenue number, by month / category / region / segment
- `mart_customer_cohorts` — cohort retention
- `customers_snapshot` — SCD2 history of the golden customer record

Every model carries tests (uniqueness, referential integrity, ranges, a custom `valid_net_revenue` test) and source freshness tests.

## Try It Locally (~10 minutes, no paid services)

```bash
# 1. Requirements
pip install dbt-postgres
# 2. Seed the demo source data (what CI does)
createdb samples
psql -d samples -f ci/demo-source-data.sql
# 3. Build everything: models + tests + snapshot
dbt build --profiles-dir ci
```

Expect: all models built, **all tests green**, snapshot loaded, `target/` artifacts with lineage docs (`dbt docs generate --profiles-dir ci`).

Point `ci/profiles.yml` at your own warehouse (Snowflake / BigQuery / Databricks) and adjust the `sources` block — the models are deliberately plain SQL.

## What This Demonstrates (for the hiring team)

| Practice | Evidence |
|----------|----------|
| Layered architecture with explicit contracts | medallion layout, layer conventions in `dbt_project.yml` |
| Quality as code | dbt tests on every model + source freshness; the [quality gate](<../data-quality/README.md>) extends this into a CI publish gate |
| Change safety | SCD2 snapshot for the golden record; `int_*` as CTEs so only gold changes hit consumers |
| CI/CD for data | GitHub Actions: postgres service → seed → `dbt build` (tests included) → docs |
| Lineage & docs | dbt artifacts are the source of the [catalog lineage graph](<../data-catalog-lineage/lineage/lineage-graph.md>) |

## Repo Map

```
.github/workflows/dbt-ci.yml   CI: seed demo data, dbt build, docs
ci/profiles.yml                postgres profile for local/CI
ci/demo-source-data.sql        seeded source tables (crm, erp)
dbt_project.yml                project config: layers, materializations
models/staging/                sources.yml + stg_* (views)
models/intermediate/           int_* (CTEs)
models/marts/                  marts (tables) + tests
snapshots/                     SCD2 snapshot (customers)
macros/                        schema naming + custom tests
ddl/                           classic star schema for relational consumers
architecture/                  design rationale
```
