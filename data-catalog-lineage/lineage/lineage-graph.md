# End-to-End Lineage (catalog project)

In production this graph is **generated** from dbt manifest + orchestrator metadata on every run.
Hand-maintained lineage rots within a quarter; captured lineage never does.

```mermaid
flowchart LR
    CRM[("CRM")] -->|job_crm_customers_nightly| BC[bronze.crm_customers]
    ERP[("ERP")] -->|job_erp_orders_nightly| BO[bronze.erp_orders]
    ERP -->|job_erp_orders_nightly| BI[bronze.erp_order_items]
    ERP -->|job_erp_products_nightly| BP[bronze.erp_products]

    BC -->|dbt: stg_customers| SC[silver.customer]
    BO -->|dbt: stg_orders| SO[silver.order]
    BI -->|dbt: stg_order_items| SI[silver.order_item]
    BP -->|dbt: stg_products| SP[silver.product]

    SO & SI & SP & SC -->|dbt: int_order_lines| M1[marts.monthly_revenue]
    SC -->|dbt: mart_customer_cohorts| M2[marts.customer_cohorts]
    SC -->|dbt snapshot: SCD2| SN[snapshots.customers]

    M1 --> D1[bi.revenue_dashboard]
    M2 --> D1
    D1 --> B[board.monthly_flash]

    SC -. quality gate (P1) .-> Q[(quality.results)]
    M1 -. quality gate (P1) .-> Q
    D1 -. depends on .-> GATE{gate: P1 pass?}
    Q --> GATE
```

## Using This Graph

| Question | How the graph answers it |
|----------|--------------------------|
| "Who is affected if CRM changes the `segment` field?" | Follow edges from `bronze.crm_customers`: customer → int_order_lines → monthly_revenue → dashboard + board pack. Known *before* the change. |
| "Why did the board's revenue move 8%?" | Walk upstream from the board pack: 2 model edges, 4 table edges, 3 jobs. Each hop has an owner and a last-run timestamp. |
| "What is safe to retire?" | Nodes with no `consumed_by` for 90 days → retirement workflow. |
| "Where does my 2 a.m. page come from?" | Reverse edges: alerting rule → dataset → producing job → source. |

## Lineage Hygiene (rules enforced in review)

1. Gold models must declare `produced_by` and `consumed_by` in the catalog.
2. A transform present in the warehouse but absent from the graph = incident (it hides blast radius).
3. Definition changes (glossary version bumps) auto-notify every consumer via this graph.
