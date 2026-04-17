# Requirement: REQ-TRN-PSEC-020

## Title

Construction Controls Near Live Training Infrastructure

## Requirement Statement

Construction activities within 15 meters of live training infrastructure **SHALL** be controlled by a documented work authorization process that includes physical barriers, restricted access credentials valid only for the construction scope, and continuous surveillance of the construction boundary.

## Rationale

Construction near live training clusters introduces risks including accidental power interruption, cable damage, dust infiltration, and unauthorized access to production equipment. Training jobs that run for hours or days are especially vulnerable to disruption. A formal work authorization process with physical barriers and restricted credentials ensures that construction personnel cannot access or inadvertently affect live training infrastructure.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Controlled proximity threshold | 15 meters from live training infrastructure |
| Work authorization | Documented and approved before work begins |
| Physical barriers | Required at construction boundary |
| Construction credentials | Time-limited, scope-limited, not valid in production zones |
| Surveillance | Continuous at construction-to-production boundary |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates a documented work authorization process for construction within 15 meters of live training infrastructure, with physical barriers, scope-limited credentials, and continuous boundary surveillance.
2. **Partial Compliance:** Vendor has a work authorization process but does not enforce physical barriers or issues credentials that are valid in production zones.
3. **Non-Compliance:** Vendor has no formal process for controlling construction near live training infrastructure.

## Dependencies

- REQ-TRN-PSEC-008
- REQ-TRN-PSEC-011

## References

- NIST SP 800-53 Rev. 5 — PE-3 (Physical Access Control), PE-18 (Location of Information System Components)
- TIA-942-B — Section 5.3 (Construction and Expansion Controls)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
