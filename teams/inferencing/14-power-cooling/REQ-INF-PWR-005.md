# Requirement: REQ-INF-PWR-005

## Title

Rack Power Design for Phased Deployment of Service Blocks, Frontend, and Network Equipment

## Requirement Statement

Each rack position **SHALL** be provisioned with documented branch circuit capacity supporting a minimum of 30 kW per rack for GPU compute nodes and 15 kW per rack for network and frontend service equipment, with power feeds pre-wired for phased deployment such that each service block can be energized independently without cross-block electrical dependencies.

## Rationale

Inferencing deployments are phased by service block to match demand growth. Rack-level power must be pre-provisioned to support independent energization of each service block, including GPU racks, top-of-rack switches, spine switches, and frontend load balancers. Without pre-wired independent feeds per service block, phased deployment requires costly electrical rework and creates scheduling dependencies that delay capacity availability.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| GPU compute node rack power | Minimum 30 kW per rack position |
| Network and frontend rack power | Minimum 15 kW per rack position |
| Phased deployment | Each service block independently energizable without cross-block dependencies |
| Branch circuit documentation | Complete per-rack branch circuit, breaker, and upstream mapping delivered before energization |
| Branch circuit loading | **SHALL NOT** exceed 80% of rated capacity under normal operation |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides documented rack power at specified minimums, independent per-service-block energization, branch loading under 80%, and complete electrical mapping per rack.
2. **Partial Compliance:** Vendor meets rack power minimums but service blocks share electrical dependencies, or documentation is incomplete.
3. **Non-Compliance:** Vendor rack power is below specified minimums, or service blocks cannot be independently energized.

## Dependencies

- REQ-INF-PWR-002
- REQ-INF-PWR-004

## References

- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- NFPA 70 (National Electrical Code, Article 210 (Branch Circuits))
- IEEE 141 (Recommended Practice for Electric Power Distribution for Industrial Plants)
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
