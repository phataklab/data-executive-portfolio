# Executive Analytics & Metric Layer

The consumer end of the stack: **one definition per number**, certified by governance, delivered in the shape executives actually use.

The problem this solves is organizational, not technical: three dashboards showing three "revenues" for the same month destroys trust in *all* of them. The fix is a **semantic (metric) layer** — metrics defined once, certified, and referenced everywhere.

## Contents

| Asset | File |
|-------|------|
| Semantic layer — 12 certified metrics | [semantic-layer/metrics.yaml](<semantic-layer/metrics.yaml>) |
| Exec KPI dashboard spec | [dashboards/executive-kpis.md](<dashboards/executive-kpis.md>) |
| Zero-dependency anomaly analysis | [notebooks/revenue_anomaly_analysis.py](<notebooks/revenue_anomaly_analysis.py>) |

## The Metric (contract every number must satisfy)

```yaml
- name: net_revenue
  label: Net Revenue
  definition: "Glossary v2: completed orders after contractual discounts, minus refunds."
  expression: "sum(net_revenue)"
  model: mart_monthly_revenue        # governed, quality-gated model — never ad hoc SQL
  time: month
  dimensions: [product_category, region, customer_segment]
  owner: CFO
  certified_by: data-governance      # v2, effective 2025-01-01
```

Rules:

1. **Dashboards reference metrics; they never re-derive them.** An analyst wanting a "new" revenue definition must go through the council — the versioned glossary entry is the artifact.
2. **Every metric has an owner with skin in the game** (the CFO, not "the data team").
3. **Certification is versioned.** A metric change is a governance event with lineage-notified consumers.
4. **Ad hoc work is labeled as such.** Un-certified exploration is fine and encouraged — it just must not masquerade as *the* number.

## Try It

```bash
python notebooks/revenue_anomaly_analysis.py
```

Zero dependencies (standard library only): synthesizes 36 months of category revenue with seasonality, plants two incidents, computes a robust seasonal baseline, flags anomalies, and prints the board-ready report. Run it, then imagine it pointed at `marts.monthly_revenue`.

## What This Demonstrates (for the hiring team)

- **Decision-grade analytics:** numbers with owners, versions, and definitions — arguments end when everyone reads the same dictionary.
- **Executive product sense:** the dashboard spec is written around the *questions an exec asks*, not the tables available.
- **From insight to action:** anomaly detection feeds the same incident machinery as the quality gate — a moving number opens a named, clocked investigation.
