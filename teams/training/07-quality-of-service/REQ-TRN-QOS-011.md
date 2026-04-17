# Requirement: REQ-TRN-QOS-011

## Title

Host-to-Host QoS Architecture Validation

## Requirement Statement

The QoS architecture **SHALL** be validated from host to host, including NIC, switch, and gateway behavior, with validation covering a minimum of 3 representative paths before production deployment.

## Rationale

QoS policies configured on individual devices may interact in unexpected ways when traffic traverses the full path. A NIC marking DSCP correctly, a leaf classifying it into the right queue, and a spine preserving the marking are each necessary but not sufficient — the end-to-end behavior must be validated as a system. Host-to-host validation confirms that the intended service treatment is actually delivered to the application, not just configured on each device in isolation.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Validation scope | Host NIC to host NIC, including all intermediate switches and any gateway devices |
| Minimum paths validated | At least 3 representative paths: intra-rack, intra-pod cross-rack, and inter-pod |
| Validation per traffic class | Each classified traffic type tested independently on each path |
| Validation metrics | DSCP preservation, correct queue assignment, expected scheduling behavior, PFC/ECN operation, and latency within expected bounds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** QoS is validated host-to-host across at least 3 representative paths; each traffic class is tested independently; DSCP, queue assignment, scheduling, PFC, ECN, and latency are verified; validation is completed before production deployment.
2. **Partial Compliance:** Validation covers fewer than 3 paths, or not all traffic classes are tested, or validation occurs after production deployment begins.
3. **Non-Compliance:** No host-to-host QoS validation is performed, or validation is limited to individual device configuration checks.

## Dependencies

- REQ-TRN-QOS-003
- REQ-TRN-QOS-009

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field (DS Field)
- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/qos-traffic-classification.md`
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
