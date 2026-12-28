# Medallion Architecture — Design Rationale

## The Shape

```mermaid
flowchart LR
    subgraph Sources["Systems of record"]
        CRM[CRM]
        ERP[ERP]
        BILL[Billing]
    end
    subgraph Bronze["BRONZE — raw & immutable"]
        b1["bronze.crm_customers"]
        b2["bronze.erp_orders"]
    end
    subgraph Silver["SILVER — stg_*  cleaned & conformed"]
        s1["silver.customer"]
        s2["silver.order"]
    end
    subgraph Gold["GOLD — decision models"]
        g1["marts.monthly_revenue"]
        g2["snapshots.customers (SCD2)"]
    end
    subgraph Apps
        a1[BI dashboards]
        a2[Board pack]
        a3[APIs / ML features]
    end
    CRM --> b1 --> s1 --> g1 --> a1 & a2 & a3
    ERP --> b2 --> s2 --> g1
    s1 --> g2
```

## Why Each Layer Is What It Is

| Decision | Choice | Rationale |
|----------|--------|-----------|
| **ELT, not ETL** | Transform in the warehouse | Modern warehouses make transforms cheap and fast; logic lives in versioned SQL (dbt), not in a black-box ETL tool. Re-runs, backfills, and audit are simple. |
| **Bronze = immutable** | Never overwrite raw | You can always re-derive everything. A source bug or a new definition = reprocess bronze, not "clean up the mess". This is the single biggest trust lever. |
| **Silver = views** | `stg_*` as views | Normalization logic must be rebuildable in seconds; views cost nothing to recreate. Conformance (golden keys, standards) happens here. |
| **Intermediate = CTEs** | `int_*` never materialized | Joins and reshaping are implementation details. Consumers never depend on them, so they can be refactored freely. |
| **Gold = tables + gates** | marts as tables, published only when the quality gate passes | Decision models need performance and stability; consumers (dashboards, board, APIs) depend on them, so they are the unit of quality control. |
| **History** | SCD2 snapshots in gold | Customers, products, and pricing change; decisions need history. Snapshot strategy = timestamp. |
| **Separation of compute** | Raw loads isolated from analytics | Bulk ingest cannot starve the analysts; each layer can be scaled/clustered independently (e.g., separate warehouses per layer). |

## Conventions (enforced in `dbt_project.yml`)

```
bronze:  <source>_<table>       owned by integration jobs   — never hand-edited
silver:  stg_<entity>           views, one per source table — conformed
interm:  int_<purpose>          CTEs                        — implementation detail
gold:    mart_<topic>           tables, quality-gated       — the published contract
snap:    <entity>_snapshot      SCD2                        — history
```

## Design Rules We Don't Break

1. **No gold model reads bronze directly.** All path through silver.
2. **No consumer reads `int_*`.** They are CTEs — by construction, nobody can.
3. **Every gold model has: an owner, a classification label, a quality tier, tests, and a documented definition.** (See the [governance framework](<../data-governance-framework/README.md>))
4. **Backfill = reprocess bronze forward.** We never hand-patch gold.
5. **Deprecation is a workflow, not a deletion.** Gold models sunset via the catalog's 90-day unused rule.

## Cost Posture

- Views/CTEs keep compute proportional to actual consumption; tables exist only where performance demands.
- Each layer can live in its own warehouse/cluster with independent scaling and cost alarms — bronze is cheap object storage, gold is fast and small.
