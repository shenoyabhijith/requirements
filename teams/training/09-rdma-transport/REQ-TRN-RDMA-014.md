# Requirement: REQ-TRN-RDMA-014

## Title

RDMA Connection Recovery After Path Failure

## Requirement Statement

The RDMA transport **SHALL** support connection recovery after a path failure, with queue pair (QP) re-establishment completing within 5 seconds of forwarding path restoration and without requiring application-level restart.

## Rationale

When a link or switch failure disrupts an RDMA path, the QP state on affected connections becomes invalid. If QP recovery requires the application to tear down and re-create connections, collective operations must restart from the last checkpoint — wasting minutes to hours of GPU compute. Transparent or rapid QP recovery — through transport-level reconnection, alternate path migration, or NIC-level failover — ensures that RDMA connections resume after the network reconverges without forcing application-level intervention.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| QP recovery time | Within 5 seconds of forwarding path restoration |
| Recovery mechanism | Transport-level reconnection, QP path migration, or NIC-assisted failover |
| Application impact | No application restart required; recovery transparent or signaled to middleware |
| Data integrity | Zero data loss or corruption during recovery; retransmission of in-flight RDMA operations |
| Recovery verification | Verified during failover testing per REQ-TRN-PERF-004 |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** QP connections recover within 5 seconds of path restoration; no application restart required; data integrity is preserved; recovery is verified during failover testing.
2. **Partial Compliance:** QP recovery occurs but takes 5-30 seconds, or application-level intervention is required for some connection types.
3. **Non-Compliance:** RDMA connections do not recover after path failure, or application restart is required for all connections.

## Dependencies

- REQ-TRN-RDMA-007
- REQ-TRN-HA-007

## References

- InfiniBand Trade Association — RoCEv2 Specification (connection management)
- IETF RFC 5765 — Security Issues Found with Session Initiation Protocol
- `research/topics/lossless-ethernet.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
