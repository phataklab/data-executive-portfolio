# Policy: Data Retention & Privacy

| | |
|---|---|
| Version | 1.0 | Accountable owner | [Head of Privacy / DPO-legal] |
| Applies to | All stores; deletion is automated, not heroic |

## Purpose

Keep data **no longer than needed** (risk & cost) and **no shorter than required** (legal & business). Deletion is a scheduled, audited operation.

## Retention Schedule (illustrative — annexes hold the full legal matrix)

| Category | Examples | Minimum | Maximum | Disposal |
|----------|----------|---------|---------|----------|
| Customer PII (L4) | names, emails, contact records | Active relationship + 24 mo | 10 y | Secure delete + certificate |
| Customer financials | invoices, payment events | Per tax law (commonly 7 y) | 10 y | Secure delete |
| Transactional / revenue | orders, line items, revenue marts | 7 y | 10 y | Archive 3 y, then delete |
| Behavioral / telemetry | clicks, events, feature stores | 13 mo | 24 mo | Delete |
| HR / employee | payroll, performance | 10 y post-separation | 15 y | Secure delete |
| Logs & audit | access logs, pipeline logs | 12 mo | 24 mo | Delete |
| Model artifacts | training sets, feature tables | 13 mo | 24 mo | Delete + retention certificate |

Rules of thumb: retention clock starts at *creation or last activity*, whichever the category defines; **legal hold overrides everything** (hold manager: [legal]).

## Privacy Obligations (GDPR / CCPA-CPRA / sectoral)

1. **Lawful basis & notice** are recorded per category in the retention annex; no new PII category is ingested without one.
2. **Subject requests** — access, rectification, erasure, portability: acknowledged ≤ 5 days, fulfilled ≤ 30 days (or documented statutory extension). Deletion propagates through lineage: warehouse, marts, backups per schedule, and any third parties per DPA.
3. **Privacy by design** — new pipelines: minimize fields ingested, mask L4 in non-prod, prefer pseudonymized joins, document the data map.
4. **International transfers** — no cross-border data flow without an approved transfer mechanism on file.
5. **Incidents** — potential privacy incidents triage per the incident policy; reportability assessed within 72 h.

## How Deletion Works in Practice

- Each table carries a `retention_class` in its catalog metadata.
- The retention scheduler (pipeline) computes expiry dates and executes deletion in production; a shadow run previews impact weekly.
- Every execution writes a **deletion certificate** (what, when, who, scope) retained with audit logs.
- Quarterly: retention compliance report to the council — on-schedule % and exceptions.
