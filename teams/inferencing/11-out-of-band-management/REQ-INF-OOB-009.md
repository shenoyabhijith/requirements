# Requirement: REQ-INF-OOB-009

## Title

Parallel BMC Firmware Update Capability

## Requirement Statement

The out-of-band management infrastructure **SHOULD** support at least 100 concurrent BMC firmware update operations using Redfish SimpleUpdate, enabling a full cluster firmware update across all GPU compute nodes within 36 hours.

## Rationale

Inferencing clusters require periodic BMC firmware updates for security patches and feature enhancements. Updating 20,000 BMCs sequentially at 10-15 minutes each would take over 140 days, making sequential updates operationally infeasible. Parallel firmware update capability with at least 100 concurrent operations reduces the full-cluster update window to approximately 33 hours, enabling firmware maintenance during planned maintenance windows without extended serving capacity reduction.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Concurrent updates | Minimum of 100 simultaneous Redfish SimpleUpdate operations |
| Update protocol | Redfish SimpleUpdate (DMTF DSP0266) |
| Per-node update time | 15 minutes or less per BMC firmware update cycle |
| Full cluster update | 36 hours or less for all GPU compute node BMCs |
| Update validation | Post-update firmware version verification on each node |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates 100 or more concurrent Redfish SimpleUpdate operations completing within 15 minutes per node, with automated post-update verification. Full cluster update completes within 36 hours.
2. **Partial Compliance:** Vendor supports parallel updates but concurrency is below 100, or full cluster update exceeds 36 hours, or post-update verification is manual.
3. **Non-Compliance:** Vendor requires sequential BMC firmware updates, or does not support Redfish SimpleUpdate for firmware lifecycle management.

## Dependencies

- REQ-INF-OOB-002
- REQ-INF-OOB-006

## References

- DMTF DSP0266 (Redfish Scalable Platforms Management API (SimpleUpdate action))
- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
