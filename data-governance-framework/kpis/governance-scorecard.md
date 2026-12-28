# Governance KPI Scorecard

What the [governance council](<../charter/data-governance-charter.md>) and the board see each quarter. Every metric has one owner; owners present, they don't proxy.

| # | Metric | Definition | Baseline (M0) | 12-mo target | Owner | Cadence |
|---|--------|------------|---------------|--------------|-------|---------|
| 1 | P1 asset ownership | % of P1 assets with named business owner + steward | ~0% | 100% | CDO | Monthly |
| 2 | Catalog coverage (P1) | % of P1 assets in catalog with complete metadata | ~0% | 100% | CDO | Monthly |
| 3 | Catalog freshness | % of catalog entries updated within 30 days of asset change | unmeasured | ≥ 90% | Steward lead | Monthly |
| 4 | P1 data quality score | 30-day rolling share of quality checks passing | unmeasured | ≥ 98% | Steward lead | Monthly |
| 5 | Quality SLO attainment | % of P1 datasets meeting all SLOs in the month | unmeasured | ≥ 95% | Steward lead | Monthly |
| 6 | Dispute resolution | Median business days from dispute logged to resolved | weeks (informal) | ≤ 5 | CDO | Monthly |
| 7 | Governed consumption | % of exec dashboards consuming certified gold models | ad hoc | 100% | DPOs | Quarterly |
| 8 | Access recertification | % of quarterly recertifications completed on time | unmeasured | 100% | CISO | Quarterly |
| 9 | Privacy SLA | % of subject requests fulfilled ≤ 30 days | unmeasured | 100% | Privacy lead | Quarterly |
| 10 | Trust index | % of surveyed business users who "trust the data" (quarterly pulse) | unmeasured | ≥ 80% | CDO | Quarterly |

## How the Board Reads This

- **Rows 1–3 = infrastructure of trust** (do we know what we have and who owns it).
- **Rows 4–5 = trust in operation** (is it actually good, and does it stay good).
- **Rows 6–10 = organization behaving like a data company** (speed, compliance, and the human score).

## Rules

1. **Failures are visible.** A missed SLO appears on the scorecard with its postmortem link — no narrative cleanup of red numbers.
2. **Every red metric carries a fix with an owner and date** in the same pack.
3. **Targets are reset at the annual charter review**, not silently.
