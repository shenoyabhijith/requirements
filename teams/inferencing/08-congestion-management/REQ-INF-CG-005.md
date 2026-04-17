# Requirement: REQ-INF-CG-005

## Title

Per-Tenant and Per-Workload Traffic Isolation

## Requirement Statement

Tenant, application, or model traffic **SHALL** be isolated logically or behaviorally where necessary to prevent one workload from monopolizing shared resources, with per-tenant bandwidth allocation enforced on shared links.

## Rationale

Multi-tenant inference platforms serve different tenants with different models, SLAs, and traffic patterns. Without isolation, a tenant running a large batch inference job can monopolize shared spine links, starving other tenants of bandwidth. Per-tenant isolation — through VRFs, per-tenant queues, or per-tenant rate limiting — ensures that each tenant receives its allocated share of resources regardless of other tenants' behavior.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Isolation mechanism | Per-tenant VRFs, per-tenant queues, or per-tenant rate limiting on shared links |
| Bandwidth enforcement | Per-tenant maximum enforced; no tenant exceeding its allocation by more than 10% |
| Minimum tenant count | Isolation verified with at least 4 concurrent tenants |
| Fair sharing | When aggregate demand exceeds capacity, bandwidth distributed proportionally to tenant allocations |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Per-tenant bandwidth allocation is enforced on shared links; no tenant exceeds allocation by more than 10%; fair sharing under congestion distributes bandwidth proportionally; verified with at least 4 tenants.
2. **Partial Compliance:** Per-tenant isolation exists but enforcement allows exceeding allocation by more than 10%, or fewer than 4 tenants are verified.
3. **Non-Compliance:** No per-tenant isolation or bandwidth enforcement exists on shared links.

## Dependencies

- REQ-INF-CG-002
- REQ-INF-CG-004

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
