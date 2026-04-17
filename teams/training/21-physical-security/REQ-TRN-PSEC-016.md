# Requirement: REQ-TRN-PSEC-016

## Title

Protection of Large-Scale GPU Clusters and Network Equipment

## Requirement Statement

Physical security controls **SHALL** protect large-scale training GPU clusters and their associated network equipment from unauthorized physical access and tampering, using locked cabinets or cages with electronic access control on 100% of racks containing training infrastructure.

## Rationale

Training clusters consist of tightly coupled GPU compute nodes and high-bandwidth network interconnects where the disruption of a single component can stall an entire distributed training job. Unauthorized physical access to racks enables equipment removal, cable disconnection, or insertion of unauthorized devices, any of which can cause multi-hour job failures and wasted GPU-hours across thousands of GPUs.

## Category

- **Domain:** Physical Security
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Rack-level access control | Electronic lock or cage with badge access on 100% of training racks |
| Tamper detection | Tamper-evident seals or sensors on all rack doors |
| Access logging | Per-rack or per-cage access events logged with identity and timestamp |
| Unauthorized access alert | Real-time alert within 60 seconds of tamper detection or forced entry |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates electronic access control on all training racks, tamper detection on all rack doors, per-rack access logging, and real-time alerting within 60 seconds.
2. **Partial Compliance:** Vendor provides rack-level locking but uses mechanical keys without logging, or lacks tamper detection or real-time alerting.
3. **Non-Compliance:** Vendor has no rack-level physical access control for training infrastructure, or racks are accessible without authentication.

## Dependencies

- REQ-TRN-PSEC-003
- REQ-TRN-PSEC-005

## References

- NIST SP 800-53 Rev. 5 — PE-3 (Physical Access Control), PE-5 (Access Control for Output Devices)
- TIA-942-B — Section 5.3.4 (Equipment Security)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
