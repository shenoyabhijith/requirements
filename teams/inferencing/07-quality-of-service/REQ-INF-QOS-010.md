# Requirement: REQ-INF-QOS-010

## Title

Documented and Validated Remarking or Class Translation

## Requirement Statement

Any remarking or translation of QoS classes **SHALL** be documented with source and destination values and validated to confirm that the intended service treatment is preserved after translation.

## Rationale

When traffic crosses a boundary — entering the fabric from a service mesh, traversing a gateway, or crossing between overlay and underlay networks — QoS markings may need to be translated. If these translations are undocumented, operators cannot trace the end-to-end QoS path. If they are unvalidated, a translation error can silently reclassify real-time inference traffic into a best-effort queue. Every translation point must be documented and tested.

## Category

- **Domain:** Quality of Service
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Documentation | Each remarking point documented with: device, interface, source DSCP/priority, destination DSCP/priority, and justification |
| Validation | Packet capture or marking-aware telemetry confirming correct translation at each remarking point |
| Translation map | Complete DSCP translation table maintained as part of the QoS policy document |
| Change control | Any new or modified translation requires validation before production deployment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All remarking points are documented with source/destination values; translations are validated via packet capture or telemetry; a complete translation table exists; changes require validation.
2. **Partial Compliance:** Remarking points are documented but not validated, or the translation table is incomplete.
3. **Non-Compliance:** Remarking occurs without documentation, or translations are not validated.

## Dependencies

- REQ-INF-QOS-008

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field (DS Field)
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
