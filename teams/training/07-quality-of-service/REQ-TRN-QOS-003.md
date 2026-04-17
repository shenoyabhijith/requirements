# Requirement: REQ-TRN-QOS-003

## Title

Consistent QoS Classification Across Hosts, Switches, and Boundaries

## Requirement Statement

QoS classification rules **SHALL** be applied consistently across hosts, switches, and transport boundaries, with 100% of devices verified against the documented QoS policy before production deployment.

## Rationale

A single device with mismatched QoS classification can silently degrade traffic for hundreds of GPU compute nodes. If a host marks RDMA traffic with the wrong DSCP, a leaf switch maps it to the wrong queue, or a gateway strips markings at a transport boundary, the entire QoS design fails for flows traversing that device. Consistency verification — automated where possible — must confirm that every host NIC, leaf switch, spine switch, and boundary device implements the same classification rules before the fabric enters production.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Verification scope | 100% of host NICs, leaf switches, spine switches, and gateway/boundary devices |
| Classification consistency | DSCP-to-queue mapping identical on all devices of the same role |
| Boundary handling | DSCP markings preserved or explicitly translated at every transport boundary with documented mapping |
| Verification method | Automated configuration audit or traffic-based verification prior to production |
| Re-verification trigger | Re-verification required after any firmware upgrade, configuration change, or device replacement |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** 100% of devices are verified against the documented QoS policy; DSCP-to-queue mappings are consistent across all devices of each role; boundary translations are documented; verification is performed before production and after changes.
2. **Partial Compliance:** Verification is performed on a sample rather than 100%, or boundary translations are implemented but not documented.
3. **Non-Compliance:** QoS classification consistency is not verified, or known inconsistencies exist without remediation.

## Dependencies

- REQ-TRN-QOS-001
- REQ-TRN-QOS-002

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field (DS Field)
- IEEE 802.1Q — Bridges and Bridged Networks (priority code point)
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
