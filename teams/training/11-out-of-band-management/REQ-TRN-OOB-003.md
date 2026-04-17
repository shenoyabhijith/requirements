# Requirement: REQ-TRN-OOB-003

## Title

Console Server Coverage for Training Infrastructure

## Requirement Statement

The out-of-band management infrastructure **SHALL** provide serial console access to 100% of network switches and GPU compute nodes in the training cluster via console servers with a minimum density of 48 serial ports per 1U rack unit, operating at 115200 baud.

## Rationale

Training jobs run for extended durations and a single unresponsive node can stall a distributed training job involving thousands of GPUs. Serial console access is the last-resort diagnostic path when a node loses network connectivity due to kernel panics, firmware corruption, or NIC failures. Full serial coverage ensures operators can diagnose and recover any node in the training cluster without physical rack access, reducing mean time to recovery and preventing extended disruptions to long-running training jobs.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Console server density | Minimum of 48 serial ports per 1U rack unit |
| Serial speed | 115200 baud |
| Device coverage | 100% of network switches and GPU compute nodes in the training cluster |
| Access method | SSH-based serial console with encrypted transport; IPMI SOL as fallback only |
| Logging | All console sessions logged with timestamps for audit trail |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides console servers at 48 ports per 1U or higher density, with serial access to 100% of training cluster network devices and GPU compute nodes at 115200 baud. SSH-based encrypted access and session logging are functional.
2. **Partial Compliance:** Vendor provides console coverage for network switches but not all GPU compute nodes, or density is below 48 ports per 1U, or session logging is not available.
3. **Non-Compliance:** Vendor does not include console servers in the management design, or serial access covers less than 50% of training infrastructure devices.

## Dependencies

- REQ-TRN-OOB-001

## References

- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
