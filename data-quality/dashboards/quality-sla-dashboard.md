# Quality SLO Dashboard (spec)

The always-on, runtime complement to the CI quality gate. Operated by stewards;
summarized into the [governance scorecard](<../../data-governance-framework/kpis/governance-scorecard.md>).

## Audience & Job-to-be-Done

| Audience | Frequency | Question it must answer in ≤ 10 seconds |
|----------|-----------|------------------------------------------|
| Steward (per domain pod) | Daily | "What is broken right now, and is it my domain?" |
| Engineering lead | Daily | "Which pipelines are degrading?" |
| CDO / Council | Monthly | "Is P1 quality trending to target?" |

## Layout

```
┌────────────────────────────────────────────────────────────────────────────┐
│ ROW 1 — the pulse                                                          │
│  [P1 SLO gauge: 30-day pass rate vs 98%]  [7-day trend sparkline]          │
│  [Freshness: % P1 loads on time]   [Open incidents: n (oldest age)]        │
├────────────────────────────────────────────────────────────────────────────┤
│ ROW 2 — where                     │ ROW 3 — which                          │
│  SLO by domain (stacked bars,     │  Rule failures by dataset (top 10,     │
│  red = missed)                    │  click → failing rules + violating %)  │
├────────────────────────────────────────────────────────────────────────────┤
│ ROW 4 — runtime health                                                    │
│  Freshness by source (age vs SLO)   │  Volume vs 30-day band (spike/drop)  │
└────────────────────────────────────────────────────────────────────────────┘
```

## Drill Paths

1. **Red tile → dataset → failing rule → violating samples** (max 20 rows) with a "file incident" button that pre-fills: dataset, tier, rule, first-seen, last-good.
2. **Domain → datasets → SLO history (90 days)** — is this a new break or chronic decay?
3. **Rule → trend** — for chronic rules, shows the pass-rate slope; chronic (< SLO for 30 days) auto-promotes to the improvement backlog.

## Alerts (routing per the operating model)

| Signal | Route | Clock |
|--------|-------|-------|
| P1 rule failure or freshness breach | Domain pod quality channel (auto-posted, names steward) | L1: 24 h |
| P1 SLO missed for 3 consecutive days | Domain DPO | L2: 3 business days |
| Board-visible metric affected | CDO | L3 immediately |

## Data Behind the Dashboard

- **Build-time results** from the [quality gate](<../scripts/quality_gate.py>) (per rule, per dataset, per run) — stored in a `quality.results` table.
- **Runtime monitors** (freshness, volume bands) from the orchestrator.
- **Incident log** (from the "file incident" action) so the dashboard and the scorecard tell the same story.

## Rules of the Road

- The dashboard shows **failures, including ours** — no filters that hide red.
- Every red tile carries its owner (the SLO's steward) directly on the tile.
- P3 (exploration) quality is *advisory* here: visible, never paging.
