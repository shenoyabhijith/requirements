# Requirement: REQ-TRN-MAINT-002

## Title

Maintainability Scope for All Major Systems at Scale

## Requirement Statement

Maintainability provisions **SHALL** apply to all major facility systems supporting 20,000 GPUs at initial deployment and **SHALL** accommodate expansion to at least 30,000 GPUs without requiring redesign of maintenance access, isolation, or service routes.

## Rationale

AI datacenter deployments grow in phases. If maintainability is scoped only for the initial 20,000-GPU deployment, expansion to 30,000 GPUs may introduce inaccessible equipment, blocked service routes, or inadequate isolation boundaries. Designing maintainability for the full expansion envelope avoids costly retrofits and protects long-term operational efficiency.

## Category

- **Domain:** Maintainability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial deployment scope | 20,000 GPUs with full maintainability coverage |
| Expansion scope | Minimum 30,000 GPUs without maintainability redesign |
| Systems covered | Power, cooling, cabling, monitoring, network, and structural access |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Design documents demonstrate maintainability provisions for all major systems at 20,000 GPUs and include explicit provisions for expansion to 30,000 GPUs without redesign of access, isolation, or service routes.
2. **Partial Compliance:** Maintainability is addressed for 20,000 GPUs but expansion provisions are incomplete or require partial redesign.
3. **Non-Compliance:** Maintainability provisions do not cover all major systems, or expansion to 30,000 GPUs requires fundamental redesign of maintenance infrastructure.

## Dependencies

- None

## References

- Uptime Institute Tier Standard: Topology
- BICSI 002 Data Center Design and Implementation Best Practices

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
