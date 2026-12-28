# Policy: Data Classification

| | |
|---|---|
| Version | 1.0 | Accountable owner | [CISO / Head of Security] |
| Applies to | All data stores, pipelines, dashboards, exports, and third-party sharing |

## Purpose

One consistent label for how sensitive data is, applied at the edge (ingest) and enforced everywhere after — so a credit card never sits in an unencrypted analytics table and a public blog post never carries a customer list.

## Classification Levels

| Level | Name | Definition | Examples |
|-------|------|------------|----------|
| 1 | **Public** | Intended for anyone | Marketing content, published pricing, press data |
| 2 | **Internal** | For employees; not harmful if leaked | Org charts, internal dashboards, non-sensitive operational data |
| 3 | **Confidential** | Business-sensitive; damage if leaked | Revenue details, margin, roadmaps, supplier terms |
| 4 | **Restricted** | Regulated or identity-level; severe harm | PII, financial accounts, health, credentials, trade secrets |

## Handling Rules by Level

| Rule | L1 | L2 | L3 | L4 |
|------|----|----|----|----|
| Access | Anyone | All employees | Role-based, need-to-know | Role-based, named approvals, break-glass for break-in |
| Encryption at rest | — | Standard | Standard | Mandatory, separate key |
| Encryption in transit | — | TLS | TLS | TLS + tokenization for high-risk fields |
| Masking in non-prod environments | — | Optional | Required for sensitive fields | **Always** (derived/pseudo-anonymized copies) |
| Export / laptop / personal devices | Allowed | Allowed | Approved workflow only | **Prohibited** |
| Third-party / SaaS processing | Allowed | Approved list | Approved + DPA | Approved + DPA + security review |
| Retention default | 3 y | 5 y | 7 y | Per retention schedule (see retention policy) |

## How Enforcement Works

1. **Label at the edge.** Ingestion jobs apply the level from a source-to-level map maintained by Security; *unlabeled data defaults to one level above its presumed sensitivity* (fail-safe, not fail-open).
2. **Labels travel.** The level is metadata on the table/column and propagates through transforms (dbt meta, catalog attribute). Downstream inherits the max of its inputs.
3. **Tooling enforces.** Warehouse ACLs, export controls, and masking pipelines are generated from labels. A human approving "L3 data to a personal sheet" never happens because the path doesn't exist.
4. **Audited quarterly.** Access recertification (see access policy) reviews L3/L4 grants; anomalous usage alerts on L4 tables.

## Exceptions

- Requested in writing, time-boxed (≤ 90 days), approved by the policy owner and the data's DPO, logged, and reviewed at the next council meeting.
