# Requirement: REQ-TRN-RT-008

## Title

BGP Graceful Restart and BFD Interaction Policy

## Requirement Statement

The training fabric **SHALL** support a configurable policy that prevents BFD-triggered session teardown from aborting BGP Graceful Restart with a restart time of up to 120 seconds on a per-peer basis.

## Rationale

During planned control-plane restarts such as software upgrades or process restarts, BGP Graceful Restart (GR) preserves the forwarding state so traffic continues flowing while the control plane recovers. However, BFD detects the control-plane interruption within 150 milliseconds and tears down the BGP session before GR can complete, causing unnecessary reconvergence across the fabric. At 30,000-GPU scale, a single uncoordinated BFD/GR interaction during a maintenance window can cascade into fabric-wide path recalculation that stalls training jobs. Explicit policy control over this interaction is essential for safe day-2 operations.

## Category

- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| GR/BFD interaction | Configurable per-peer policy to suppress BFD teardown during GR |
| Graceful Restart restart time | Configurable up to a minimum of 120 seconds |
| Forwarding preservation | Forwarding entries retained in hardware during GR restart period |
| Scope | Applicable to all eBGP peerings on leaf and spine switches |
| Planned maintenance behavior | BFD suppression activatable before planned control-plane restart without impacting BFD on other peers |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates per-peer configuration that suppresses BFD session teardown during BGP Graceful Restart, with forwarding state preserved in hardware for the full GR restart period, and BFD remaining active on all other peers not undergoing maintenance.
2. **Partial Compliance:** Vendor supports GR and BFD independently but requires disabling BFD globally or per-interface rather than per-peer during maintenance, or forwarding state preservation is limited to less than 120 seconds.
3. **Non-Compliance:** Vendor cannot prevent BFD from tearing down BGP sessions during Graceful Restart, or does not support Graceful Restart with forwarding preservation.

## Dependencies

- REQ-TRN-RT-001
- REQ-TRN-RT-007

## References

- IETF RFC 4724 (Graceful Restart Mechanism for BGP)
- IETF RFC 5880 (Bidirectional Forwarding Detection (BFD))
- IETF RFC 7938 (Use of BGP in Large-Scale Data Centers)
- `research/topics/bgp-fabric-routing.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
