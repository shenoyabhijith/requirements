# Requirement: REQ-TRN-QOS-009

## Title

End-to-End QoS Marking Preservation

## Requirement Statement

QoS markings **SHALL** be preserved or appropriately translated across the full data path, with DSCP values verified as intact at each hop from source NIC to destination NIC. Intermediate devices **SHALL NOT** overwrite, ignore, or inconsistently reinterpret traffic markings in a way that defeats end-to-end QoS policy intent.

## Rationale

If any device in the path overwrites, strips, or remaps a DSCP value, downstream devices classify the traffic incorrectly — RDMA traffic may land in a lossy queue, CNP may lose its priority, or storage traffic may be treated as best-effort. In a multi-tier fabric with potentially different device vendors or OS versions at different tiers, marking preservation must be explicitly verified rather than assumed. A single device that silently rewrites DSCP can degrade RDMA performance for every flow traversing it.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Marking preservation | DSCP values unchanged from source NIC to destination NIC on all intra-fabric paths |
| DSCP trust | All switch ports carrying classified traffic SHALL trust incoming DSCP markings |
| Reclassification prohibition | No device SHALL reclassify traffic to a different DSCP or queue unless explicitly documented in the QoS policy |
| Default DSCP override | Devices SHALL NOT apply a default DSCP of zero to classified traffic |
| Verification coverage | 100% of device roles (host NIC, leaf, spine, super-spine) verified |
| Translation documentation | Any intentional DSCP translation at a boundary device documented with source and destination values |
| Verification method | Packet capture or marking-aware telemetry confirming DSCP at ingress and egress of each hop |
| Audit capability | Configuration auditable to confirm DSCP trust state on 100% of ports |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** DSCP values are verified as preserved at each hop from source to destination; any intentional translations are documented; verification covers 100% of device roles; packet capture or telemetry confirms marking integrity.
2. **Partial Compliance:** Marking preservation is verified at endpoints but not at intermediate hops, or translations exist without documentation.
3. **Non-Compliance:** DSCP markings are not verified end-to-end, or devices are known to overwrite markings without documented justification.

## Dependencies

- REQ-TRN-QOS-001
- REQ-TRN-QOS-003

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field (DS Field)
- IETF RFC 2475 — An Architecture for Differentiated Services
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
