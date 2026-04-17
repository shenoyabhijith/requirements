# Requirement: REQ-TRN-PSEC-006

## Title

Role-Differentiated Access Controls

## Requirement Statement

The access control system **SHALL** enforce separate, role-specific access policies for a minimum of four personnel categories: operations staff, contractors, visitors, and delivery personnel, with each category granted only the minimum access required for their defined function.

## Rationale

Different personnel categories present different risk profiles and operational needs. Operations staff require routine access to critical zones, while contractors, visitors, and delivery personnel need limited, time-bounded access. Differentiating access by role reduces the attack surface and limits exposure of critical infrastructure to personnel who do not need direct access to GPU clusters or network equipment.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum personnel categories | 4 (operations staff, contractors, visitors, delivery personnel) |
| Least-privilege enforcement | Each category limited to minimum required zones |
| Temporary credential expiration | Contractor and visitor credentials **SHALL** expire within 24 hours or at end of authorized period, whichever is shorter |
| Delivery access scope | Limited to loading dock and staging areas only |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates at least four role-specific access policies with least-privilege zone assignments, automatic expiration for temporary credentials within 24 hours, and delivery access restricted to loading and staging areas.
2. **Partial Compliance:** Vendor provides role differentiation but does not enforce automatic credential expiration or allows delivery personnel beyond staging areas.
3. **Non-Compliance:** Vendor applies a single access policy to all personnel categories or has no role differentiation.

## Dependencies

- REQ-TRN-PSEC-003
- REQ-TRN-PSEC-005

## References

- NIST SP 800-53 Rev. 5 (PE-2 (Physical Access Authorizations), AC-6 (Least Privilege))
- TIA-942-B (Section 5.3.4 (Access Control))

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
