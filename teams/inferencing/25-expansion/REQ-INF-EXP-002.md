# Requirement: REQ-INF-EXP-002

## Title

Inference Growth Through Modular Service Blocks Aligned with Fault-Domain Boundaries

## Requirement Statement

Inference infrastructure growth **SHALL** follow a modular service-block deployment model where each block aligns with a single fault domain and contains a self-consistent set of GPU compute nodes, network fabric, power distribution, and cooling capacity.

## Rationale

Inference services require high availability and predictable blast radius during failures. Service blocks that align with fault-domain boundaries ensure that a power, cooling, or network failure within one block does not affect inference capacity in other blocks. This alignment also simplifies load-balancer configuration, capacity planning, and maintenance scheduling by providing well-defined, independently manageable units of inference capacity.

## Category

- **Domain:** Expansion
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Block size | Each service block **SHALL** contain between 128 and 1,024 GPUs |
| Fault-domain alignment | Each block contained entirely within a single fault domain with no shared single points of failure across block boundaries |
| Internal completeness | Each block includes compute, network fabric, power, and cooling as a self-contained set |
| Maximum blast radius | Failure of any single block **SHALL** affect no more than 5% of total inference capacity |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a modular service-block model with blocks of 128 to 1,024 GPUs, each aligned to a single fault domain, internally complete, and with failure blast radius limited to 5% or less of total inference capacity.
2. **Partial Compliance:** Vendor uses a modular approach but blocks share dependencies across fault domains, or blast radius exceeds 5%.
3. **Non-Compliance:** Vendor does not use fault-domain-aligned service blocks for inference growth.

## Dependencies

- REQ-INF-EXP-001

## References

- Uptime Institute Tier Standard: Topology
- Open Compute Project (Data Center Facility v2.0)

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
