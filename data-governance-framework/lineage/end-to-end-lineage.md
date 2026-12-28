# End-to-End Data Lineage

The lineage of the revenue example end to end. In production this is **captured automatically** (dbt + orchestration metadata into the catalog) — the diagram is generated, not hand-drawn. Hand-drawn lineage rots; captured lineage doesn't.

```mermaid
flowchart LR
    subgraph Sources
        CRM[("CRM<br/>(customers)")]
        ERP[("ERP<br/>(orders, items, products)")]
    end

    subgraph Bronze ["Bronze — raw, immutable, all history"]
        BC[crm_customers]
        BO[erp_orders]
        BI[erp_order_items]
        BP[erp_products]
    end

    subgraph Silver ["Silver — cleaned, conformed, tested"]
        SC[customer]
        SO[order]
        SI[order_item]
        SP[product]
    end

    subgraph Gold ["Gold — decision models (quality-gated)"]
        M1[monthly_revenue]
        M2[customer_cohorts]
    end

    subgraph Apps
        D1[Revenue dashboard]
        D2[Cohort/retention view]
        B[Board monthly pack]
    end

    CRM -->|nightly ingest| BC
    ERP -->|nightly ingest| BO
    ERP -->|nightly ingest| BI
    ERP -->|nightly ingest| BP

    BC -->|stg_customers| SC
    BO -->|stg_orders| SO
    BI -->|stg_order_items| SI
    BP -->|stg_products| SP

    SO -->|int_order_lines| M1
    SI -->|int_order_lines| M1
    SP -->|int_order_lines| M1
    SC -->|int_order_lines| M1

    M1 --> D1
    M1 --> B
    M2 --> D2
    SC -->|cohort logic| M2
```

## Why This Diagram Exists

1. **Impact analysis:** change the CRM's `segment` field? Trace the edges: `customer → int_order_lines → monthly_revenue → 3 consumers`. The blast radius is known *before* the change ships.
2. **Root-cause speed:** a number moves on the board pack? Walk the edges upstream in minutes, not days.
3. **Trust by design:** every gold model is reachable from a named source system with a named steward. Orphan tables (no source, no consumer) are flagged as catalog debt.

## Lineage Hygiene Rules

- Gold models must declare their sources and consumers (catalog fields) — enforced at review.
- Any model with **no documented consumer for 90 days** enters the retirement workflow (notify → archive → delete per retention schedule).
- Lineage is captured from metadata (dbt + orchestrator); if a transform appears in the warehouse but not in lineage, it is an incident.
