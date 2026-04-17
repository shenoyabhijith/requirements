# Requirement: REQ-INF-OOB-003

## Title

Console Server Port Density and Serial Access

## Requirement Statement

The out-of-band management infrastructure **SHALL** provide serial console access to 100% of network devices and GPU compute nodes via console servers with a minimum density of 48 serial ports per 1U rack unit, operating at 115200 baud.

## Rationale

Inferencing clusters must maintain always-on serving availability. When a node or switch loses network connectivity and SSH access, serial console is the last-resort management path for diagnosing boot failures, kernel panics, and firmware issues. Full serial coverage ensures that no device in the inferencing infrastructure is unreachable during a network outage, minimizing time to recovery and reducing the risk of extended service interruptions.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Console server density | Minimum of 48 serial ports per 1U rack unit |
| Serial speed | 115200 baud |
| Device coverage | 100% of network switches and GPU compute nodes |
| Access method | SSH-based serial console with encrypted transport; IPMI SOL as fallback only |
| Logging | All console sessions logged with timestamps for audit trail |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides console servers at 48 ports per 1U or higher density, with serial access to 100% of network devices and GPU compute nodes at 115200 baud. SSH-based encrypted console access is available with session logging.
2. **Partial Compliance:** Vendor provides console server coverage for network switches but not GPU compute nodes, or console server density is below 48 ports per 1U, or session logging is not available.
3. **Non-Compliance:** Vendor does not include console servers in the management design, or serial access covers less than 50% of infrastructure devices.

## Dependencies

- REQ-INF-OOB-001

## References

- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
