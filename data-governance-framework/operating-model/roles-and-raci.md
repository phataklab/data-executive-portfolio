# Roles & RACI

**R** = Responsible (does the work) · **A** = Accountable (one per activity; answerable) · **C** = Consulted · **I** = Informed

## The Roles

| Role | Seat | What they do |
|------|------|--------------|
| **CDO** (Chief Data Officer) | 0.5 FTE exec | Owns the charter, budget, and final dispute resolution |
| **Data Governance Council** | Part-time, quarterly | Approves standards & policies; reviews scorecard |
| **Domain DPO** (Data Product Owner) | Part-time business exec per domain | Accountable for their domain's data outcomes |
| **Data Stewards** | 1–2 part-time per domain | Day-to-day: definitions, master data, quality triage, catalog curation |
| **Data Engineering** | On-demand | Builds pipelines, enforces standards technically (models, gates, lineage capture) |
| **Security & Privacy** | On-demand | Classification enforcement, access, retention, incident response |
| **Data Science / Analytics** | On-demand | Consumes governed models; proposes new metrics |

## RACI Matrix

| Activity | CDO | Council | DPO | Stewards | Eng | Sec/Priv | Sci/An |
|----------|-----|---------|-----|----------|-----|----------|--------|
| Approve enterprise data standards | A | R | C | C | C | I | I |
| Approve / revise governance policies | A | R | C | C | C | C | I |
| Resolve cross-domain data disputes | **R/A** | C | R | C | I | I | I |
| Define business glossary terms | I | I | A | **R** | I | I | C |
| Curate data catalog entries | I | I | A | **R** | C | I | C |
| Approve access requests (sensitive data) | I | I | C | A | R | C | I |
| Daily quality monitoring & triage | I | I | C | **R** | R | I | I |
| P1 quality incident response | I | I | A | R | **R** | C | C |
| Master data changes (golden record) | I | I | A | **R** | C | C | I |
| Retention & privacy actions | I | C | C | C | R | **R/A** | I |
| Onboard new data source | I | I | A | C | **R** | C | I |
| Governance budget & tooling | **R/A** | C | I | I | C | C | I |

## How to Read This in Practice

- **One A per activity, always.** If you find yourself looking for who is accountable and cannot answer, that row is a gap to fix — not a reason to skip the activity.
- **Stewards are empowered, not decorated.** Their R/A cells are the point: definition changes, master-data corrections, and quality triage happen at steward speed (days), not council speed (quarters).
- **Council is a quarter-sized instrument.** It approves; it does not operate.
