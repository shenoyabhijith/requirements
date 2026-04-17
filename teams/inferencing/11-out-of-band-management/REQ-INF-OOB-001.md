# Requirement: REQ-INF-OOB-001

## Title

Physical Separation of Management Network

## Requirement Statement

The out-of-band management network **SHALL** be physically separated from the production data-plane fabric using dedicated management NICs, management switches, and management cabling with no shared links or switching infrastructure between the management and data-plane networks.

## Rationale

Inferencing clusters require always-on management access to maintain serving availability. A physically separated management network ensures that operators retain console access, power control, and firmware management capabilities even during a complete data-plane failure. Logical-only separation via VLANs or VRFs risks losing management access during the same switch or link failures that affect production traffic, delaying incident response and extending service outages.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Separation type | Physical — dedicated NICs, switches, and cabling |
| Management NIC per node | Minimum of 1 dedicated management NIC per GPU compute node |
| Shared infrastructure | Zero shared links, switches, or patch panels between management and data-plane networks |
| Operational independence | Management network fully operational during complete data-plane outage |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor design shows physically separate management NICs, management switches, and management cabling with no shared infrastructure. Management network remains fully operational when the data-plane fabric is entirely down.
2. **Partial Compliance:** Vendor provides dedicated management NICs but shares some switching infrastructure (e.g., management VLAN on data-plane ToR switches), or management access depends on data-plane links for some nodes.
3. **Non-Compliance:** Vendor relies on logical separation only (VLAN or VRF on data-plane switches) for management traffic, or management access is lost when the data-plane fabric fails.

## Dependencies

- None

## References

- `research/topics/oob-management.md`
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
