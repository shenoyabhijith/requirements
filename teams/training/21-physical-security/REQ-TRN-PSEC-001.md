# Requirement: REQ-TRN-PSEC-001

## Title

Layered Physical Security Model

## Requirement Statement

The facility **SHALL** implement a layered physical security model providing distinct, independently controlled security boundaries for a minimum of seven zones: perimeter, building envelope, white space (data halls), electrical rooms, mechanical rooms, network rooms, and control rooms.

## Rationale

A defense-in-depth approach ensures that compromise of one security layer does not grant unrestricted access to critical infrastructure supporting 20,000 GPUs. Layered controls allow operators to assign progressively stricter access policies as personnel move closer to live compute and network equipment, reducing the risk of accidental or malicious disruption to AI workloads.

## Category

- **Domain:** Physical Security
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum security layers | 7 (perimeter, building, white space, electrical, mechanical, network, control rooms) |
| Independent access control per layer | Required for each zone boundary |
| Layer bypass prevention | No single credential **SHALL** grant access to more than 2 consecutive layers without re-authentication |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates a security design with at least seven independently controlled zones, each with its own access control boundary and policy enforcement point, and no credential bypasses more than two consecutive layers.
2. **Partial Compliance:** Vendor provides layered security but combines two or more critical zones under a single access boundary or allows credentials to bypass three or more layers.
3. **Non-Compliance:** Vendor provides no layered security model, or relies on a single access boundary for the entire facility.

## Dependencies

- None

## References

- NIST SP 800-53 Rev. 5 (PE (Physical and Environmental Protection) family)
- TIA-942-B (Telecommunications Infrastructure Standard for Data Centers, Section 5 (Architectural))
- NIST SP 800-46 (Guide to Enterprise Telework, Remote Access, and BYOD Security (physical access principles))

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
