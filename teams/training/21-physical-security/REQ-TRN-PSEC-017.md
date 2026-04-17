# Requirement: REQ-TRN-PSEC-017

## Title

Training Pod Security Zone Segmentation

## Requirement Statement

Training pods **SHALL** be segmented into distinct physical security zones aligned with operational ownership, such that each pod or group of pods operates within a security boundary with independent access control, and no single credential grants access to more than 2 training pod zones without documented justification.

## Rationale

Large-scale training deployments may span multiple pods managed by different operational teams or serving different training jobs. Segmenting pods into independently controlled security zones limits the blast radius of a credential compromise and prevents personnel working on one training job from inadvertently or intentionally disrupting another. This segmentation supports multi-tenancy and operational isolation at the physical layer.

## Category

- **Domain:** Physical Security
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Zone granularity | Per pod or per pod group, aligned with operational ownership |
| Independent access control | Required at each zone boundary |
| Maximum zones per credential | 2 training pod zones without documented exception |
| Exception review | At least every 90 days |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates training pods segmented into independently controlled security zones, credential scope limited to 2 zones without exception, and exceptions reviewed at least every 90 days.
2. **Partial Compliance:** Vendor segments pods but does not enforce credential scope limits or lacks exception review processes.
3. **Non-Compliance:** Vendor applies a single security zone to all training pods with no segmentation.

## Dependencies

- REQ-TRN-PSEC-005
- REQ-TRN-PSEC-016

## References

- NIST SP 800-53 Rev. 5 (PE-3 (Physical Access Control), AC-6 (Least Privilege))
- TIA-942-B (Section 5.3 (Security Zones))

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
