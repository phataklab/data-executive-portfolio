# Policy: Master Data Management (MDM)

| | |
|---|---|
| Version | 1.0 | Accountable owner | [CDO] — domain execution: DPOs |
| Applies to | Golden records: **Customer, Product, Employee, Vendor, Location** |

## Purpose

One authoritative "golden record" per real-world entity, so that *the same customer is the same customer* in the warehouse, the CRM, finance, and the dashboards.

## Domains & Stewardship

| Domain | Golden record | System of record | Stewards |
|--------|---------------|------------------|----------|
| Customer | Account + key contacts | CRM | 2 (rev ops + customer ops) |
| Product | SKU + commercial attributes | PIM/ERP | 1 (pricing or catalog) |
| Employee | HR core | HRIS | 1 (HRIS owner) |
| Vendor | Supplier master | Procurement/ERP | 1 |
| Location | Site / warehouse | ERP | 1 |

## Golden Record Lifecycle

```
candidates → matching → survivorship → publish → change monitoring
              │              │             │          │
        deterministic +   steward rules   to the     drift alerts
        probabilistic     for conflicts   gold layer  (source change
        match engine                       (versioned)  without approval)
```

1. **Match:** deterministic keys first (tax ID, domain, phone), fuzzy below threshold → steward queue.
2. **Survivorship:** attribute-level precedence rules (e.g., CRM wins for contact fields, ERP wins for billing); unresolvable conflicts → steward decision, logged.
3. **Publish:** golden record versioned in the gold layer (SCD2 where history matters); consumers join to it, never to source duplicates.
4. **Change monitoring:** source-side changes to governing attributes alert the steward; silent drift is a finding.

## Quality Targets (on the scorecard)

| Metric | Target |
|--------|--------|
| Duplicate rate (probabilistic, post-stewardship) | ≤ 0.5% |
| Match precision / recall (sampled audit, monthly) | ≥ 99% / ≥ 95% |
| Median steward decision time | ≤ 2 business days |
| Golden record coverage of revenue | ≥ 99% of revenue joins cleanly |

## Rules of Engagement

- Source systems keep their own copies; **the golden record is the join contract** for analytics.
- No consumer builds its own de-duplication hack against the golden record without a steward sign-off.
- MDM stores are L3/L4-classified and follow the access and retention policies.
