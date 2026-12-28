# Stewardship Operating Model

How governance actually runs week to week. The document is intentionally boring: a fixed rhythm, named seats, and escalation ladders.

## Structure

```
CDO
└── Data Governance Council (quarterly, 90 min, charter + scorecard + decisions)
    ├── Customer Pod   (DPO: [name], Stewards: [n], Eng counterpart: [name])
    ├── Product Pod
    ├── Finance Pod
    └── Operations Pod
```

Each pod owns its domain's: definitions & glossary · master data · quality triage · catalog entries · disputes within the domain.

## Cadence

| Rhythm | Forum | Seats | Standing agenda |
|--------|-------|-------|-----------------|
| **Daily (async)** | Quality channel | Eng + stewards | Freshness alerts, rule failures, pipeline breaks — auto-posted by monitoring |
| **Weekly, 30 min** | Domain pod sync | DPO + stewards + eng counterpart | Quality SLOs, dispute queue, master-data backlog, catalog debt |
| **Monthly, 45 min** | Council working session | CDO + DPOs + sec/priv | Cross-domain disputes, policy exceptions, onboarding queue |
| **Quarterly, 90 min** | Governance council | Full council | Scorecard vs targets, standards ratification, budget, charter review |

## Escalation Ladder (data incidents & disputes)

| Level | Who | Clock | Trigger |
|-------|-----|-------|---------|
| **L1** | Steward + engineer | 24 h | Rule failure, freshness breach, definition question |
| **L2** | Domain DPO | 3 business days | L1 unresolved, or affects a P1 asset / exec dashboard |
| **L3** | CDO | 5 business days | Cross-domain, board-visible, or privacy-impacting |

Every L2+ incident gets a written postmortem (5-why) within one week; findings land in the improvement backlog with an owner.

## Onboarding a New Data Source (checklist)

1. **Business case** — who consumes it, which decisions (DPO files).
2. **Classification** — assign level per the classification policy (Security).
3. **Stewardship** — name steward + DPO before the first load (charter rule: *no asset without an owner*).
4. **Quality tier** — P1/P2/P3 with SLOs; rules authored in the quality rule catalog.
5. **Catalog entry** — created in the same PR as the pipeline (tooling auto-captures lineage).
6. **CI gate** — pipeline only promotes to the curated layer when the quality gate passes.

## Change Management for Standards

- Standards (definitions, naming, modeling) change via written proposal → pod review → council ratification → versioned in the repo.
- Emergency changes: CDO may act unilaterally; ratified at next council or reversed.
- Every standard has a version and an effective date; models must cite the version they implement.

## Enablement

- **Training:** 90-minute "working with governed data" onboarding for all analysts; annual recert for stewards.
- **Feedback loop:** every quarter the council reviews the 5 most-cited consumer complaints; the top two get funded fixes.
