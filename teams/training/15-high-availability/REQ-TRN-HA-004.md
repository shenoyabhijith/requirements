# Requirement: REQ-TRN-HA-004

## Title

Continued Operation During Single Component Failure

## Requirement Statement

The training fabric **SHALL** support continued operation during the loss of any single link, single transceiver, or single switch, with all single-component failures detected and alerted within 60 seconds, within the bounds of the engineered failure domain.

## Rationale

Hardware failures are routine in a fabric with thousands of links, transceivers, and switches. The network must continue forwarding traffic — with reduced capacity but without outage — when any single component fails. Training jobs that span thousands of GPUs for days at a time cannot tolerate fabric-level outages for individual component failures. Designing for continued operation within defined failure domains ensures that hardware failures are absorbed by redundancy rather than propagated to the application layer.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Link failure tolerance | Fabric continues forwarding with no traffic blackholing after any single link failure |
| Transceiver failure tolerance | Fabric continues forwarding after any single transceiver failure; monitoring alerts within 30 seconds |
| Switch failure tolerance | Fabric continues forwarding after any single switch failure with traffic rerouted to surviving paths |
| Failure domain boundary | Documented failure domains with blast-radius analysis showing which nodes and jobs are affected by each failure type |
| Recovery detection | All single-component failures detected and alerted within 60 seconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates continued fabric operation after a single link, transceiver, or switch failure; failure domains are documented with blast-radius analysis; all failures are detected and alerted within 60 seconds; no traffic blackholing occurs.
2. **Partial Compliance:** Fabric tolerates single-component failures but failure domains are not documented, or alerting exceeds 60 seconds, or transient blackholing occurs during convergence.
3. **Non-Compliance:** A single link, transceiver, or switch failure causes fabric-level outage or uncontrolled traffic loss beyond the convergence window.

## Dependencies

- REQ-TRN-HA-001
- REQ-TRN-HA-002

## References

- RFC 5880 (Bidirectional Forwarding Detection (BFD))
- RFC 7938 (Use of BGP in Large-Scale Data Centers)
- `research/topics/high-availability-convergence.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
