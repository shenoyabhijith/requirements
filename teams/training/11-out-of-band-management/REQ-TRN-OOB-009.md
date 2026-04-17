# Requirement: REQ-TRN-OOB-009

## Title

Non-Disruptive BMC Firmware Update at Scale

## Requirement Statement

The out-of-band management infrastructure **SHOULD** support rolling BMC firmware updates with at least 100 concurrent Redfish SimpleUpdate operations, completing without disrupting running training jobs or requiring GPU compute node reboots.

## Rationale

Training jobs run for days or weeks, and rebooting a node for a BMC firmware update aborts the training job running on that node and can stall the entire distributed job across thousands of GPUs. Non-disruptive BMC firmware updates that avoid host reboots allow operators to maintain firmware currency without scheduling extended maintenance windows or waiting for job completion. Rolling updates with concurrency of 100 or more enable fleet-wide firmware maintenance within planned windows while training jobs continue.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Concurrent updates | Minimum of 100 simultaneous Redfish SimpleUpdate operations |
| Host impact | BMC firmware update without GPU compute node reboot |
| Update protocol | Redfish SimpleUpdate (DMTF DSP0266) |
| Rolling strategy | Update applied in batches, avoiding simultaneous update of nodes in the same training job |
| Post-update verification | Automated firmware version confirmation after each update |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates 100+ concurrent BMC firmware updates via Redfish SimpleUpdate without requiring host reboots. Rolling update strategy avoids disrupting active training jobs. Automated post-update verification is included.
2. **Partial Compliance:** Vendor supports parallel updates but BMC firmware activation requires a host reboot, or concurrency is below 100, or rolling strategy does not account for active training job placement.
3. **Non-Compliance:** Vendor requires sequential firmware updates with host reboots, or BMC firmware updates cannot be performed while training jobs are running.

## Dependencies

- REQ-TRN-OOB-002
- REQ-TRN-OOB-006

## References

- DMTF DSP0266 (Redfish Scalable Platforms Management API (SimpleUpdate action))
- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
