# Requirement: REQ-TRN-LB-009

## Title

RDMA Traffic Exclusion from Stateful Load Balancing

## Requirement Statement

The design **SHALL NOT** place RDMA traffic behind traditional stateful load balancing devices unless the application and transport have been explicitly validated for that behavior.

## Rationale

RDMA over Converged Ethernet (RoCEv2) relies on lossless transport with extremely low latency and tight congestion-control feedback loops. Traditional stateful load balancers introduce additional latency, may reorder packets, and can interfere with ECN marking and PFC pause propagation — all of which degrade or break RDMA transport. In distributed training, where collective operations (AllReduce, AllGather) traverse the RDMA fabric across thousands of GPUs, any disruption to the transport causes job stalls and reduced GPU utilization. RDMA traffic must bypass stateful load balancing unless a specific application has been validated to tolerate it.

## Category

- **Domain:** Load Balancing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| RDMA transport protocol | RoCEv2 (UDP port 4791) |
| Stateful inspection | Prohibited for RDMA traffic unless explicitly validated |
| Validation requirement | Documented test results showing RDMA performance (latency, throughput, completion rate) is unaffected by the load balancing device |
| Traffic identification | RDMA traffic identified by DSCP marking, UDP port, or VLAN assignment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor design ensures RDMA traffic (RoCEv2) does not traverse stateful load balancing devices; if any exception exists, vendor provides documented validation test results proving that RDMA latency, throughput, and completion rate are unaffected.
2. **Partial Compliance:** Vendor design routes some RDMA traffic through stateful devices but provides partial validation evidence, or the separation is implemented but not consistently enforced across all pods.
3. **Non-Compliance:** Vendor places RDMA traffic behind stateful load balancing devices without validation, or the design does not distinguish RDMA traffic from general application traffic for load balancing purposes.

## Dependencies

- REQ-TRN-LB-001
- REQ-TRN-LB-010

## References

- RFC 4391 — Transmission of IP Datagrams over InfiniBand
- Supplement to InfiniBand Architecture Specification Volume 1, Release 1.2.1 — RoCEv2
- `research/topics/lossless-ethernet.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
