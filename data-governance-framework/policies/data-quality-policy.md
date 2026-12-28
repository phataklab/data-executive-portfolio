# Policy: Data Quality Standards

| | |
|---|---|
| Version | 1.0 | Accountable owner | [Chief Data Officer] |
| Applies to | All curated (silver/gold) data; source data governed by standards |

## Purpose

Quality is a *contract*, not a vibe. This policy defines what "good" means, who promises it, and what happens when it is broken.

## The Six Dimensions (definitions we all agree on)

| Dimension | Definition | Example rule |
|-----------|------------|--------------|
| **Accuracy** | Values reflect the real world | `net_revenue >= 0`; price within plausible band |
| **Completeness** | Required values are present | `customer.email` not-null rate ≥ 99.5% |
| **Uniqueness** | No unintended duplicates | `customer_id` unique in the golden record |
| **Consistency** | Same value, same meaning, across systems | Warehouse customer count reconciles with CRM within 1% |
| **Timeliness** | Available by its promised time | P1 loads fresh within 26 h |
| **Validity** | Values conform to allowed formats/ranges | `status ∈ {completed, refunded, cancelled}` |

## Quality Tiers & SLOs

| Tier | What it is | Example | SLO: pass rate | SLO: detection | SLO: resolution |
|------|------------|---------|----------------|----------------|-----------------|
| **P1** | Board/exec-facing, MDM, contractual | revenue marts, golden customer | ≥ 98% of checks | ≤ 24 h | ≤ 5 business days |
| **P2** | Important operational | cohort/retention marts | ≥ 95% | ≤ 48 h | ≤ 10 business days |
| **P3** | Exploration/sandbox | ad-hoc extracts | ≥ 90% (advisory) | best effort | backlog |

## Enforcement

1. **Static (build time).** Every dbt model carries tests; the [quality gate](<../../data-quality/README.md>) runs the rule catalog in CI. **A P1 dataset that misses its SLO fails the build** — it is not published to the gold layer or the dashboards that consume it.
2. **Dynamic (runtime).** Freshness and volume swings monitored on every load; alerts route to the domain pod's quality channel.
3. **Cross-system (daily).** Reconciliation checks between system of record and warehouse for P1 facts (revenue, headcount, bookings).
4. **Human.** Stewards triage within the tier clock; P1 breaches always get a written postmortem (5-why) and a backlog item.

## Reporting

A P1 quality score (share of checks passing, 30-day rolling) is on the [governance scorecard](<../kpis/governance-scorecard.md>) and in the board pack, **including failures**. We do not report quality we have not measured.

## Exceptions

Waivers are time-boxed (≤ 30 days), approved by the DPO + CDO, and appear on the scorecard as open risk.
