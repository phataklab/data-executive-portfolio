# Data Governance Charter

| | |
|---|---|
| **Version** | 1.0 |
| **Owner** | Chief Data Officer |
| **Approved by** | [CEO / Executive Committee] |
| **Review cycle** | Annual (owner: CDO) |

## 1. Mission

Ensure that every decision in the organization is made with data that is **trusted, understandable, and secure** — and that the cost and risk of that data are known and controlled.

## 2. Objectives

1. **One definition** for every number that matters (revenue, customer, product, margin), used consistently across systems and dashboards.
2. **Known ownership** for every critical data asset: 100% of P1 assets have a named business owner and steward.
3. **Measured quality:** data quality is measured, SLA'd, and reported to the board; breaches trigger a defined response.
4. **Controlled risk:** classification, access, and retention rules are enforced by default, not by hope.
5. **Predictable cost:** the governance program operates within an approved budget with documented ROI.

## 3. Scope

**In scope:** all data the organization stores, moves, or publishes — warehouse, lake, BI, MDM stores, and outbound APIs/products.

**Out of scope (governed by influence, not control):** source-system operational databases (governed via standards published to system owners), personal files on endpoints, vendor-managed SaaS analytics outside the estate.

## 4. Principles

1. **Data is an asset with owners** — not a by-product of IT.
2. **Trust is earned by measurement.** We publish quality scores, including our failures.
3. **Useful by default.** Data is shared within its classification level; friction is added only where risk demands it.
4. **Security & privacy are design inputs**, not end-of-line gates.
5. **Everything has a lifecycle.** Every asset is created, used, decayed, and retired on purpose.

## 5. Structure

```
Chief Data Officer
├── Data Governance Council        (quarterly; domain DPOs, IT, security, finance)
│   ├── Customer Domain Pod        (DPO + 2 stewards + engineering counterpart)
│   ├── Product Domain Pod
│   ├── Finance Domain Pod
│   └── Operations Domain Pod
└── Governance Enablement          (catalog ops, tooling, training)
```

Full role definitions and decision rights: [Roles & RACI](<../operating-model/roles-and-raci.md>).

## 6. Decision Rights (summary)

- **Council** approves standards and policies.
- **CDO** is the final arbiter of cross-domain disputes.
- **Stewards** own day-to-day decisions inside their domain (definitions, master-data changes, quality triage).
- Anything not explicitly delegated escalates to the council agenda.

## 7. Success — first 12 months

| Outcome | Baseline | Target |
|---------|----------|--------|
| P1 assets with named owner | ~0% | 100% |
| P1 assets in catalog | ~0% | 100% |
| P1 data quality score | unmeasured | ≥ 98% of checks passing |
| Median time to resolve a data dispute | weeks (informal) | ≤ 5 business days |
| Exec dashboards consuming governed models | ad hoc | 100% |

Detailed definitions and owners: [Governance KPI scorecard](<../kpis/governance-scorecard.md>).

## 8. Governance of This Charter

Changes follow pull-request discipline: proposed in writing, reviewed by the council, versioned here.

| Version | Date | Change |
|---------|------|--------|
| 1.0 | [YYYY-MM] | Initial approval |
