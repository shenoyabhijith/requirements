# Requirement: REQ-INF-QOS-006

## Title

Fairness Controls to Prevent Disproportionate Bandwidth Consumption

## Requirement Statement

The system **SHALL** enforce fairness controls sufficient to prevent a single tenant, application, or model class from consuming more than 150% of its allocated bandwidth share on any shared link.

## Rationale

Without fairness enforcement, a single tenant with a popular model or a batch inference job can monopolize shared fabric links, starving other tenants of bandwidth. Fairness controls — through per-tenant rate limiting, weighted scheduling, or traffic shaping — ensure that no single consumer takes more than its allocated share, protecting all tenants' SLAs on shared infrastructure.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum bandwidth per consumer | No tenant, application, or model class exceeding 150% of allocated share on any shared link |
| Enforcement mechanism | Per-tenant rate limiting, DWRR scheduling, or traffic shaping |
| Enforcement point | Enforced at leaf switch ingress for server-facing ports |
| Minimum tenant count | Fairness verified with at least 4 concurrent tenants |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** No tenant exceeds 150% of allocated bandwidth on any shared link; enforcement is at leaf ingress; fairness is verified with at least 4 concurrent tenants.
2. **Partial Compliance:** Fairness is enforced but some tenants exceed 150% (up to 200%), or verification covers fewer than 4 tenants.
3. **Non-Compliance:** No fairness controls exist, or a single tenant can monopolize shared links without restriction.

## Dependencies

- REQ-INF-QOS-003

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
