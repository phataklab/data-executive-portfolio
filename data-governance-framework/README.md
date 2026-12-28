# Data Governance Framework

A complete, deployable data-governance operating system: from board-level charter to day-to-day stewardship cadence, from policies to the scorecard that reports back to the board.

This is the flagship of the portfolio. It shows how I stand up a governance function that the **business owns**, the **platform enforces**, and the **board can see** — without becoming a bureaucracy.

## Design Principles

1. **Small core document set.** Five policies, one charter, one operating model. Everything else is derivative.
2. **Policies are written to be enforced.** Every policy names a tool, a gate, a frequency, and an escalation path. A policy that can't be enforced is a poster.
3. **Business-owned, tech-operated.** Every policy names a *business* accountable owner. IT executes.
4. **80% now, 100% later.** A running framework in 90 days beats a perfect framework in 18 months.

## Contents

| Area | Document |
|------|----------|
| Charter | [Data Governance Charter](<charter/data-governance-charter.md>) |
| Operating model | [Stewardship Operating Model & Cadence](<operating-model/stewardship-operating-model.md>) |
| Decision rights | [Roles & RACI](<operating-model/roles-and-raci.md>) |
| Policy | [Data Classification](<policies/data-classification-policy.md>) |
| Policy | [Data Quality Standards](<policies/data-quality-policy.md>) |
| Policy | [Data Access & Security](<policies/data-access-and-security-policy.md>) |
| Policy | [Data Retention & Privacy](<policies/data-retention-and-privacy-policy.md>) |
| Policy | [Master Data Management](<policies/master-data-management-policy.md>) |
| Discovery | [Catalog sample](<data-catalog/catalog-sample.yaml>) · [Business glossary](<data-catalog/business-glossary.yaml>) |
| Lineage | [End-to-end lineage](<lineage/end-to-end-lineage.md>) |
| Accountability | [Governance KPI scorecard](<kpis/governance-scorecard.md>) |

## The 30 / 60 / 90-Day Rollout

| Phase | Focus | Exit criteria |
|-------|-------|---------------|
| **Day 0–30 — Stand up** | Approve charter, name council + domain DPOs/stewards, classify P1 assets, baseline quality | Charter signed; P1 assets identified; quality baseline measured |
| **Day 31–60 — Instrument** | Publish the five policies, stand up catalog for P1 assets, wire quality gate into the warehouse CI, first access recertification | 100% of P1 assets cataloged & owned; CI gate live |
| **Day 61–90 — Operate** | Run cadence (weekly pods, monthly council), publish first board scorecard, start improvement backlog | Two consecutive on-time council cycles; board pack delivered |

## Adapting to Your Organization

- **SMB / mid-market:** collapse the council into a monthly 45-minute sync; keep the same documents, fewer seats.
- **Enterprise / regulated:** add a risk & compliance seat to the council; the classification and retention policies were written to absorb regulatory annexes.
- **Tooling is deliberately neutral.** Every artifact here is tool-agnostic (Markdown, YAML, dbt, SQL). The framework travels across Collibra, Alation, DataHub, Atlan, dbt, Airflow, Snowflake, BigQuery, Databricks.
