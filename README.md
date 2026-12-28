# Data & Governance Executive Portfolio

> Working proof of practice: **data governance**, **data warehousing**, **data quality**, **data catalog & lineage**, and **executive analytics** — each built as a real, runnable, adaptable project.

Every project in this portfolio is written the way I deploy it in an organization: real documents, real code, real operating cadence. Not slide decks.

## The Projects

| # | Project | Domain | What's inside | What it demonstrates |
|---|---------|--------|---------------|----------------------|
| 1 | [Data Governance Framework](<data-governance-framework/README.md>) | **Governance** | Charter, operating model, RACI, five enforceable policies, catalog sample, lineage, board KPI scorecard | Stands up a full governance function in ~90 days |
| 2 | [Modern Data Warehouse](<modern-data-warehouse/README.md>) | **Warehousing** | Medallion ELT architecture, dbt models (staging → intermediate → marts), tests, SCD2 snapshot, CI/CD that builds green | Ships a trusted platform fast; "quality as code" |
| 3 | [Data Quality & Observability](<data-quality/README.md>) | **Quality** | Machine-readable rule catalog, CI quality gate (runs on synthetic data), SLO dashboard spec | Trust is measured and enforced, not assumed |
| 4 | [Data Catalog, Lineage & Glossary](<data-catalog-lineage/README.md>) | **Discovery** | YAML catalog as source of truth, end-to-end lineage graph, business glossary | One shared language between business and technology |
| 5 | [Executive Analytics & Metric Layer](<analytics/README.md>) | **Analytics** | Semantic layer with certified metrics, exec KPI dashboard spec, zero-dependency anomaly analysis | One number, one definition — decision-grade analytics |

## How to Read This Portfolio

- **Hiring manager / executive** → read each project's README. Each maps directly to a leadership competency and a business outcome.
- **Technical reviewer** → run the [dbt warehouse](<modern-data-warehouse/README.md>), the [quality gate](<data-quality/README.md>), and the [anomaly notebook](<analytics/notebooks/revenue_anomaly_analysis.py>). Everything runs locally with no paid services.
- **Board member** → read the [governance charter](<data-governance-framework/charter/data-governance-charter.md>) and the [governance KPI scorecard](<data-governance-framework/kpis/governance-scorecard.md>).

## About

**[Your Name]** — [Executive Title, e.g., Chief Data Officer / VP Data & Analytics]

[2–3 sentences: years of experience, industries, scale of data platforms and organizations led, signature achievements.]

- [you@domain.com] · [linkedin.com/in/you] · [City — open to remote/relocation]

## Core Competencies → Where the Evidence Is

| Competency | Evidence in this portfolio |
|------------|----------------------------|
| Governance operating model & stewardship | Charter, RACI, cadence, MDM policy ([project 1](<data-governance-framework/README.md>)) |
| Data platform architecture | Medallion + dbt + CI/CD warehouse ([project 2](<modern-data-warehouse/README.md>)) |
| Data quality & trust | Rule catalog, CI gate, SLO dashboard, board scorecard ([projects 1 & 3](<data-quality/README.md>)) |
| Data catalog, lineage & stewardship at scale | YAML catalog, lineage graph, business glossary ([project 4](<data-catalog-lineage/README.md>)) |
| Privacy, risk & compliance | Classification, access, retention policies ([project 1](<data-governance-framework/README.md>)) |
| Executive analytics & metric layer | Certified metrics, KPI dashboards, anomaly detection ([project 5](<analytics/README.md>)) |
| Cross-functional leadership | Every project is designed for the business + IT + security to operate together |

---

*All code is original and written for demonstration. All datasets are synthetic; any resemblance to real companies is coincidental.*
