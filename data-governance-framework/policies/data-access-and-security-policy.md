# Policy: Data Access & Security

| | |
|---|---|
| Version | 1.0 | Accountable owner | [CISO] |
| Applies to | Warehouse, lake, BI, MDM stores, and any system holding classified data |

## Principles

1. **Least privilege** — access is granted for a specific need, for the narrowest scope, for the shortest time.
2. **Role-based by default, identity-based for the sensitive** — L1–L2 via roles; L3–L4 via named approvals.
3. **No standing over-privilege** — admin and break-glass access is logged and never idle.
4. **Every grant has an expiry** and is re-confirmed on a schedule.

## Roles (data estate)

| Role | Typical access |
|------|----------------|
| **Consumer** | Read on marts within their classification scope; BI dashboards |
| **Analyst** | Consumer + query tools + P2 exploration; no L4 raw |
| **Developer** | Analyst + curated-layer write (via governed models); no production source write |
| **Steward** | Their domain's assets incl. master-data write; L4 within domain with named approval |
| **Admin** | Infrastructure; break-glass only, session-recorded, 48 h auto-expiry |

## Lifecycle

| Event | Action | Clock |
|-------|--------|-------|
| **Joiner** | Role template applied on first day; no L3/L4 until training complete | Day 1 |
| **Mover** | Access re-scoped to new role; old access removed | ≤ 5 business days |
| **Leaver** | All access revoked same day (automated, HR feed) | Same day |
| **Recertification** | Owners confirm their direct reports' access quarterly; unused-for-90-days access auto-flagged for removal | Quarterly |

## Sensitive Data (L3/L4)

- Grants require **two approvals**: the data's business owner (DPO) *and* Security.
- Break-glass access: request in the incident channel → auto-grant 2 h → full session log → post-use review.
- L4 fields are tokenized/masked in non-production and in any third-party tooling by default.

## Audit

- All access to L3/L4 is logged and retained 12 months.
- Quarterly: access recertification report + anomaly review (volume spikes, after-hours bulk exports) published to the council.
- Findings land in the risk register with an owner and due date.
