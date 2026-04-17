# Requirement: REQ-TRN-LB-004

## Title

Stateful Failover for Session Continuity

## Requirement Statement

The load balancing solution **SHALL** support stateful failover or equivalent resilience mechanisms where session continuity is required.

## Rationale

Long-running API sessions, model-upload transfers, and checkpoint-retrieval operations can span minutes or hours. If a load balancer fails and session state is lost, in-progress operations must restart from the beginning, wasting time and GPU resources. Stateful failover preserves connection and session state across a load balancer failure, preventing disruption to active transactions and reducing recovery time for dependent workloads.

## Category

- **Domain:** Load Balancing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Session state synchronization | Real-time or near-real-time between redundant instances |
| State synchronization latency | Maximum 500 milliseconds between primary and standby |
| Session types preserved | TCP connections, HTTP sessions, and TLS sessions |
| Session table capacity | Minimum 1,000,000 concurrent sessions per redundant pair |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates stateful failover that preserves TCP, HTTP, and TLS session state with synchronization latency of 500 milliseconds or less; session table supports at least 1,000,000 concurrent sessions; active sessions survive a single load balancer component failure without client-visible interruption.
2. **Partial Compliance:** Vendor supports stateful failover but synchronization latency exceeds 500 milliseconds, session table capacity is below 1,000,000, or only a subset of session types (TCP, HTTP, TLS) are preserved.
3. **Non-Compliance:** Vendor does not support stateful failover, or all active sessions are dropped upon a load balancer component failure.

## Dependencies

- REQ-TRN-LB-001
- REQ-TRN-LB-003

## References

- RFC 6824 (TCP Extensions for Multipath Operation with Multiple Addresses)
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
