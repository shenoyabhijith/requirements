# Requirement: REQ-TRN-OOB-010

## Title

Emergency Recovery via Out-of-Band Network

## Requirement Statement

The out-of-band management infrastructure **SHALL** enable full emergency recovery of any GPU compute node — including remote power cycling, serial console access, and operating system re-provisioning — using only the OOB management network when the training data-plane fabric is completely unavailable.

## Rationale

Training fabric failures can render nodes unreachable via the data plane, but training operations cannot resume until affected nodes are recovered. If emergency recovery depends on the same failed fabric, operators face a circular dependency that extends downtime indefinitely. Full OOB emergency recovery capability ensures that operators can power-cycle hung nodes, access BIOS/UEFI configuration via serial console, and re-provision the operating system entirely through the management network, restoring nodes to operational state and enabling training jobs to resume without waiting for data-plane repair.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Power control | Remote power on, off, and cycle via BMC (Redfish or IPMI) |
| Console access | Serial console access to BIOS/UEFI and OS via console server or BMC SOL |
| OS re-provisioning | Full operating system installation via OOB network (iPXE/UEFI HTTP Boot) |
| Data-plane dependency | Zero — all recovery operations functional with training fabric completely down |
| Recovery scope | Any individual GPU compute node or network switch in the training cluster |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates complete node recovery — power cycle, serial console access, and OS re-provisioning — performed entirely via the OOB management network with the training data-plane fabric disabled. Recovery is possible for any node in the cluster.
2. **Partial Compliance:** Vendor provides power control and console access via OOB but OS re-provisioning requires data-plane connectivity, or recovery is limited to a subset of nodes.
3. **Non-Compliance:** Vendor cannot perform node recovery without data-plane connectivity, or OOB capabilities are limited to power control only without console or provisioning access.

## Dependencies

- REQ-TRN-OOB-001
- REQ-TRN-OOB-002
- REQ-TRN-OOB-003
- REQ-TRN-OOB-005

## References

- DMTF DSP0266 (Redfish Scalable Platforms Management API)
- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
