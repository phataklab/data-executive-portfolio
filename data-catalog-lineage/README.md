# Data Catalog, Lineage & Business Glossary

The discovery layer: how people **find** data, **understand** it, and **trust** what they find.

Built tool-agnostic on purpose: the catalog and glossary are **YAML files — the source of truth** — which render into whatever platform you run (DataHub, Collibra, Alation, Atlan) or, at small scale, into static docs. The platform is a presentation layer; the files are the contract. That keeps the organization portable and keeps the cost of truth low.

## Contents

| Asset | File |
|-------|------|
| Catalog (11 assets: 4 bronze · 4 silver · 2 gold · 1 BI app) | [assets/catalog.yaml](<assets/catalog.yaml>) |
| End-to-end lineage (generated-style, with jobs) | [lineage/lineage-graph.md](<lineage/lineage-graph.md>) |
| Business glossary (12 certified terms) | [glossary/glossary.yaml](<glossary/glossary.yaml>) |

## The Catalog Record (what every asset must carry)

```yaml
- id: silver.customer
  name: customer (golden record)
  layer: silver
  domain: customer
  description: >
    One canonical customer per account…
  business_owner: VP Customer Operations     # accountable for the value
  data_steward: [steward]                   # day-to-day decisions
  technical_owner: [eng]                    # keeps it running
  classification: 4                         # per classification policy
  quality_tier: P1                          # SLOs in the quality rule catalog
  produced_by: job_crm_customers_nightly    # lineage in
  consumed_by: [marts.monthly_revenue, …]   # lineage out
  certified: true                           # governance sign-off
```

An asset **without an owner is not in the catalog.** That single rule does most of the governance work.

## Operating Model for the Catalog

| Activity | Cadence | Owner |
|----------|---------|-------|
| Auto-capture (lineage, schemas, consumers) | Continuous (dbt + orchestrator → catalog) | Platform |
| Steward curation (descriptions, definitions, owners) | Weekly pod sync | Stewards |
| Certification (gold models) | Per release, DPO + CDO sign-off | Governance |
| Freshness check (metadata > 30 days stale) | Monthly | Steward lead |
| Retirement (no consumer 90 days) | Monthly workflow: notify → archive → delete | Stewards |

## Glossary Discipline

- Terms are **versioned** (v1, v2…) with an effective date and an owner.
- Every gold model and dashboard must cite the term version it implements.
- When a definition changes: proposal → council ratification → version bump → notify consumers via lineage (the "definition changed" blast radius is visible in the lineage graph).
- Synonyms are listed *and* retired terms are kept, so "the old revenue number" is explainable, not a mystery.

## What This Demonstrates (for the hiring team)

- **Findability** — a newcomer can answer "what is the revenue number, who owns it, and where does it come from?" in one file.
- **Impact analysis** — change a field; see every consumer before you break a board pack.
- **Portability** — the truth lives in versioned files, not in a $500k platform's database.
- **Living metadata** — capture is automated; humans curate the part machines can't (meaning, ownership, intent).
