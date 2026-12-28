# Data Quality & Observability

The quality half of trust. Three pieces working together:

1. **A machine-readable rule catalog** ([`rules/quality-rules.yaml`](<rules/quality-rules.yaml>)) — every governed dataset declares its tier, SLO, and rules.
2. **A CI quality gate** ([`scripts/quality_gate.py`](<scripts/quality_gate.py>)) — runs the catalog after every build; **a P1 dataset that misses its SLO fails the pipeline** and gold is not published.
3. **An SLO dashboard spec** ([`dashboards/quality-sla-dashboard.md`](<dashboards/quality-sla-dashboard.md>)) — the always-on runtime view that stewards operate.

Together they implement the [quality policy](<../data-governance-framework/policies/data-quality-policy.md>): static checks at build time, dynamic monitoring at runtime, and an accountable human loop.

## The Publish Gate (how it fits the pipeline)

```
dbt build (silver)
   └──► quality_gate.py ──PASS──► publish gold · open dashboards
                │
                └────FAIL────► gold held at last-good · alert domain pod (L1 clock starts)
```

A broken or low-quality model simply **cannot reach a business consumer**. The last known-good gold data keeps serving; the incident is paged to the owning pod with the failing rules attached.

## Try It (runs anywhere, no warehouse, no paid services)

```bash
pip install pyyaml        # once. (A JSON rules file works with zero deps.)

# Seed synthetic data WITH planted defects — watch the gate correctly fail a P1 dataset:
python scripts/quality_gate.py --rules rules/quality-rules.yaml --demo

# Same seed, no planted defects — watch the gate pass:
python scripts/quality_gate.py --rules rules/quality-rules.yaml --demo --clean
```

Output: per-dataset score vs SLO, the exact failing rules, and a verdict. Exit code `0/1` is CI-ready.

## Adapting to Production

| Piece | Production form |
|-------|-----------------|
| Rule catalog | Same YAML, imported into the catalog/quality tool (Collibra, Ataccama, Monte Carlo, Elementary/Elementary-style dbt tests, Soda…) — the YAML is the contract, the tool is swappable |
| Gate | The same script with the SQLite adapter swapped for your warehouse (one function: `run_sql`), invoked as a post-`dbt build` step or an orchestrator sensor |
| Rules | dbt tests cover structural quality; the catalog adds **business-quality rules** (ranges, cross-table consistency, reconciliation) that dbt doesn't express well |
| Runtime | Freshness + volume-swing monitors feed the SLO dashboard; P1 breaches page the steward channel |

## What This Demonstrates (for the hiring team)

- Quality as **code and contracts**, not heroic dashboards.
- **Fail-safe publishing**: consumers are protected without human heroics at 2 a.m.
- **Measured honesty**: the SLO dashboard shows failures, and the board scorecard does too.
- Cheap to start: the whole demo is standard library + one YAML file.
