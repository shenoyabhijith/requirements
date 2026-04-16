# Requirement: REQ-INF-PWR-002

## Title

Electrical Infrastructure Supporting Horizontal Growth from 20,000 to 30,000 GPUs

## Requirement Statement

The electrical distribution system **SHALL** be designed to support horizontal scaling from an initial deployment of 20,000 GPUs to a minimum of 30,000 GPUs, with pre-provisioned electrical infrastructure (switchgear, bus ducts, transformer capacity, and conduit pathways) sufficient to energize each expansion increment without modifying or de-energizing existing electrical systems serving active inferencing workloads.

## Rationale

Inferencing services must remain available during infrastructure expansion to maintain user-facing service commitments. Electrical systems that require modification to existing live circuits during expansion introduce outage risk to production services. Pre-provisioned infrastructure enables growth without service disruption, reduces expansion lead times, and ensures that each increment can be energized safely alongside active workloads.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial deployment | 20,000 GPUs fully powered |
| Expansion target | Minimum 30,000 GPUs |
| Pre-provisioned elements | Switchgear, bus ducts, transformer capacity, and conduit pathways for full expansion |
| Impact on existing systems | Zero modification or de-energization of existing electrical systems during expansion |
| Expansion increment size | Each increment **SHALL** support a minimum of 1,000 GPUs with associated network and service equipment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates pre-provisioned electrical infrastructure for 30,000 GPUs, with documented expansion increments deployable without modifying or de-energizing existing systems.
2. **Partial Compliance:** Vendor supports expansion to 30,000 GPUs but requires minor modifications to existing electrical systems, or not all infrastructure elements are pre-provisioned.
3. **Non-Compliance:** Vendor expansion plan requires de-energizing existing systems, or electrical infrastructure cannot support growth beyond 20,000 GPUs without major rework.

## Dependencies

- REQ-INF-PWR-001
- REQ-INF-PWR-011

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- NFPA 70 — National Electrical Code
- IEEE 141 — Recommended Practice for Electric Power Distribution for Industrial Plants
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
