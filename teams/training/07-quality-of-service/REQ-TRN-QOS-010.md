# Requirement: REQ-TRN-QOS-010

## Title

Prohibition of Inconsistent Marking Reinterpretation

## Requirement Statement

Intermediate devices **SHALL NOT** overwrite, ignore, or inconsistently reinterpret traffic markings in a way that defeats end-to-end QoS policy intent.

## Rationale

In multi-vendor or multi-OS fabrics, different devices may have different default behaviors for DSCP handling — some trust incoming markings, others reclassify based on ingress port, and others apply default DSCP of zero to all traffic. Any of these behaviors, if not explicitly controlled, silently defeats the QoS policy. This requirement establishes that all devices must either preserve markings as-is or apply an explicitly documented and approved translation — no device may silently alter QoS treatment.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| DSCP trust | All switch ports carrying classified traffic SHALL trust incoming DSCP markings |
| Reclassification prohibition | No device SHALL reclassify traffic to a different DSCP or queue unless explicitly documented in the QoS policy |
| Default DSCP override | Devices SHALL NOT apply a default DSCP of zero to classified traffic |
| Audit capability | Configuration auditable to confirm DSCP trust state on 100% of ports |

## Compliance Criteria

1. **Full Compliance:** All ports trust incoming DSCP; no device reclassifies traffic without policy documentation; default DSCP override is disabled on all classified traffic ports; DSCP trust state is auditable across 100% of ports.
2. **Partial Compliance:** DSCP trust is configured on most ports but some ports reclassify due to default settings, or audit capability is not available.
3. **Non-Compliance:** Devices overwrite DSCP markings without documentation, or DSCP trust is not configured on classified traffic ports.

## Dependencies

- REQ-TRN-QOS-009

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field (DS Field)
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
