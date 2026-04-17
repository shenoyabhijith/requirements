# Requirement: REQ-TRN-FIRE-002

## Title

Fire Protection Scalability from 20,000 to 30,000 GPUs

## Requirement Statement

The fire protection system **SHALL** be designed to support a facility housing 20,000 GPUs at initial deployment and **SHALL** remain effective without major system redesign through expansion to at least 30,000 GPUs, including additional detection zones, suppression coverage, and alarm capacity to accommodate expansion areas.

## Rationale

GPU datacenter deployments grow in phases. Fire protection infrastructure that cannot scale with the facility forces costly retrofits that disrupt live operations and may leave expansion areas unprotected during construction. Designing for a 30,000-GPU ceiling ensures fire and life safety systems keep pace with capacity growth without compromising protection in operational zones.

## Category

- **Domain:** Fire Protection
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial GPU capacity | 20,000 GPUs |
| Expansion GPU capacity | 30,000 GPUs minimum |
| Fire alarm panel spare capacity | Minimum 30% spare addressable points at initial deployment |
| Suppression zone expandability | Pre-engineered piping stubs or provisions for at least 50% additional floor area |
| Detection zone scalability | System architecture supports addition of detection zones without replacing head-end equipment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Fire protection design documents demonstrate scalability from 20,000 to 30,000 GPUs; fire alarm panel has at least 30% spare capacity at initial deployment; suppression piping provisions exist for expansion areas; and detection system head-end supports additional zones without replacement.
2. **Partial Compliance:** System supports initial deployment but expansion requires partial head-end replacement or suppression piping redesign.
3. **Non-Compliance:** Fire protection system cannot accommodate expansion beyond initial deployment without full redesign.

## Dependencies

- REQ-TRN-FIRE-001
- REQ-TRN-FIRE-013

## References

- NFPA 75: Standard for the Fire Protection of Information Technology Equipment
- NFPA 76: Standard for the Fire Protection of Telecommunications Facilities
- International Building Code (IBC)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
