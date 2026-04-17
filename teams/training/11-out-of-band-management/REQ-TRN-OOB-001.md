# Requirement: REQ-TRN-OOB-001

## Title

Physical Separation of Management Network from Training Fabric

## Requirement Statement

The out-of-band management network **SHALL** be physically separated from the training data-plane fabric using dedicated management NICs, management switches, and management cabling, and the management network shall remain fully operational during a complete training fabric outage.

## Rationale

Training clusters run long-duration jobs that can span days or weeks. When the training fabric experiences failures, operators must retain out-of-band access to diagnose issues, power-cycle nodes, and collect logs without depending on the failed data-plane infrastructure. Physical separation eliminates the risk that a training fabric failure simultaneously removes management access, which would delay recovery and extend job completion time for all affected training runs.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Separation type | Physical — dedicated NICs, switches, and cabling |
| Management NIC per node | Minimum of 1 dedicated management NIC per GPU compute node |
| Shared infrastructure | Zero shared links, switches, or patch panels between management and training fabric |
| Operational independence | Management network fully operational during complete training fabric outage |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor design shows physically separate management NICs, management switches, and management cabling with no shared infrastructure. Management network remains fully operational when the training fabric is entirely down. Vendor provides a test procedure demonstrating management access during simulated data-plane failure.
2. **Partial Compliance:** Vendor provides dedicated management NICs but shares some switching infrastructure (e.g., management VLAN on training ToR switches), or management access depends on training fabric links for some nodes.
3. **Non-Compliance:** Vendor relies on logical separation only (VLAN or VRF on training fabric switches) for management traffic, or management access is lost when the training fabric fails.

## Dependencies

- None

## References

- `research/topics/oob-management.md`
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
