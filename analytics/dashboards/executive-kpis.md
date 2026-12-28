# Executive KPI Dashboard (spec)

One screen. Six tiles. Every number a certified metric from the [semantic layer](<../semantic-layer/metrics.yaml>).
Written around the questions an exec asks in the first 30 seconds — not around the tables we happen to have.

## The Four Questions (and the tile that answers each)

| Question | Tile | Metric(s) |
|----------|------|-----------|
| **How big are we?** | Revenue | net_revenue + 12-mo trend + YoY |
| **Where is growth coming from?** | Mix | net_revenue by product_category (stacked) |
| **Is it healthy or bought?** | Unit economics | revenue_per_active_customer, aov, discount_rate |
| **Is the base durable?** | Retention | nrr, churn_rate, cohort retention curve |

## Layout

```
┌──────────────────────────────────────────────────────────────────────────┐
│  NET REVENUE   $X.X M   ▲ Y% MoM · Z% YoY     [12-mo trend + guide]     │
│ ─────────────────────────────────────────────────────────────────────────│
│  REVENUE BY CATEGORY          │  UNIT ECONOMICS                        │
│  (stacked bars, 12 mo,        │  $/active customer   AOV   disc. rate   │
│   click → category detail)    │  (3 KPIs, each w/ 3-mo sparkline)       │
│ ─────────────────────────────────────────────────────────────────────────│
│  RETENTION                    │  FLAGSHIP ACCOUNTS (churn risk)         │
│  NRR · churn · cohort curve   │  top-10 accounts: status, days to       │
│  (cohort triangle)            │  renewal, health score                  │
└──────────────────────────────────────────────────────────────────────────┘
```

## Design Rules

1. **Every tile: value + delta + trend + owner on hover.** An exec should never ask "what does this measure?" — the hover shows the glossary definition and its owner.
2. **Drill paths are the product.** Revenue tile → category → region → segment → accounts. Five hops maximum, each with the same six metrics re-scoped.
3. **Anomalies are inline, not in a separate tool.** A month outside its seasonal baseline (see [anomaly notebook](<../notebooks/revenue_anomaly_analysis.py>)) shows a ⚠ with one line of context — "⚠ Sep: −18% vs baseline — support category, incident #4821 (resolved)."
4. **No raw-table escapes.** The only queries this dashboard runs are against governed marts via the metric layer.
5. **Access:** L3-classified; exec team + CDO + CISO. Export is watermarked; no L4 anywhere on this screen.

## Refresh & Trust

| Aspect | Choice |
|--------|--------|
| Freshness | Nightly build + quality gate; "as of" timestamp visible top-right (data never pretends to be live) |
| Quality | Consumes P1 datasets only; if the gate last failed, the dashboard shows a banner: "revenue figures pending quality review — last good: [date]" |
| Change control | Tile changes are metric-layer PRs reviewed by the metric owner — a new tile cannot invent a number |
