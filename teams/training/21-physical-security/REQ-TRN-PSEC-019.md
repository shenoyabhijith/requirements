# Requirement: REQ-TRN-PSEC-019

## Title

Protection of Training Interconnect and Patching Zones

## Requirement Statement

Critical interconnect areas and fiber/cable patching zones serving training GPU clusters **SHALL** be enclosed in locked rooms or cages with electronic access control, and **SHALL** be monitored by continuous surveillance with a minimum resolution of 1080p.

## Rationale

GPU interconnect fabric patching zones are single points of failure for distributed training jobs that depend on high-bandwidth, low-latency collective operations. Unauthorized access to these areas can result in cable disconnection, fiber damage, or insertion of unauthorized taps, any of which can halt training across thousands of GPUs. Physical enclosure with electronic access control and surveillance provides both prevention and forensic capability.

## Category

- **Domain:** Physical Security
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Enclosure type | Locked room or cage with electronic badge access |
| Surveillance resolution | Minimum 1080p (1920×1080 pixels) |
| Surveillance mode | Continuous (24×7) |
| Access logging | All entry and exit events logged with identity and timestamp |
| Coverage | 100% of interconnect and patching zones serving training clusters |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates locked enclosures with electronic access control and continuous 1080p surveillance covering 100% of training interconnect and patching zones, with full access logging.
2. **Partial Compliance:** Vendor encloses most patching zones but some remain open, or surveillance resolution is below 1080p, or access logging is incomplete.
3. **Non-Compliance:** Vendor has no physical enclosure or access control for interconnect and patching zones serving training clusters.

## Dependencies

- REQ-TRN-PSEC-016
- REQ-TRN-PSEC-009

## References

- NIST SP 800-53 Rev. 5 — PE-3 (Physical Access Control), PE-4 (Access Control for Transmission Medium)
- TIA-942-B — Section 5.3.4 (Cable Plant Security)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
