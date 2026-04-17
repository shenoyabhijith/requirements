# Requirement: REQ-TRN-CG-010

## Title

End-to-End Congestion Parameter Validation

## Requirement Statement

Congestion management parameters **SHALL** be validated end-to-end across the full forwarding path and not configured in isolation per device, with validation covering a minimum of 3 representative paths spanning leaf-spine-leaf.

## Rationale

ECN thresholds, PFC headroom, DCQCN rate parameters, and buffer allocations interact across multiple hops. A threshold configured correctly on one switch may cause unexpected behavior when combined with different settings on adjacent switches — for example, an ECN Kmax that is appropriate for a leaf may be too aggressive for a spine with different buffer depth. End-to-end validation ensures that the congestion management stack operates correctly across the full path, not just at each individual device.

## Category

- **Domain:** Congestion Management
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Validation scope | Full forwarding path from source NIC through leaf-spine-leaf to destination NIC |
| Minimum paths validated | At least 3 representative paths: intra-rack, intra-pod cross-rack, and inter-pod |
| Parameters validated | ECN thresholds (Kmin/Kmax), PFC headroom, DCQCN rate parameters, buffer allocations, and queue scheduling weights |
| Validation method | Traffic injection at each path with congestion-inducing load patterns; verification that ECN, PFC, and DCQCN interact correctly |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor validates congestion parameters end-to-end across at least 3 representative paths (intra-rack, intra-pod, inter-pod); ECN, PFC, DCQCN, and buffer interactions are verified under congestion load; results are documented per path.
2. **Partial Compliance:** Vendor validates parameters on individual devices but does not perform end-to-end path validation, or validates fewer than 3 representative paths.
3. **Non-Compliance:** Congestion parameters are configured per device without any end-to-end validation, or validation results are not documented.

## Dependencies

- REQ-TRN-CG-001
- REQ-TRN-CG-005

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- IETF RFC 3168 — Explicit Congestion Notification (ECN)
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
