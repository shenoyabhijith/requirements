# Requirement: REQ-INF-HA-003

## Title

Inference Request Redistribution Away from Failed Components

## Requirement Statement

The architecture **SHALL** allow inference requests to be redistributed away from failed nodes, failed racks, or failed pods within 5 seconds of failure detection.

## Rationale

When a GPU compute node, rack, or pod fails, in-flight requests to that component are lost. The system must redirect new requests to healthy backends as quickly as possible to minimize the number of affected requests. Health checking and load balancer integration must operate fast enough that the failure window — the time between component failure and successful redistribution — is bounded and short enough to meet service-level objectives.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Redistribution time | New requests redirected within 5 seconds of failure detection |
| Health check interval | Load balancer health checks at minimum 1-second intervals |
| Failure scopes | Node failure, rack failure (all nodes in one rack), and pod failure (all nodes in one pod) |
| Backend pool update | Failed backend removed from active pool within 3 seconds of health check failure |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Inference requests are redistributed to healthy backends within 5 seconds of failure detection; health checks run at 1-second intervals; failed backends are removed within 3 seconds; redistribution works for node, rack, and pod failures.
2. **Partial Compliance:** Redistribution occurs but takes 5-15 seconds, or health checks run at intervals greater than 1 second.
3. **Non-Compliance:** No automatic redistribution mechanism exists, or redistribution takes more than 15 seconds.

## Dependencies

- REQ-INF-HA-001
- REQ-INF-HA-002
- REQ-TRN-LB-002

## References

- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
