# Requirement: REQ-TRN-LB-010

## Title

Separation of Front-End Load Balancing and RDMA Transport Domains

## Requirement Statement

Front-end service load balancing and backend RDMA transport domains **SHALL** be logically or physically separated where necessary to prevent performance degradation.

## Rationale

Front-end load balancing handles bursty, connection-oriented north-south traffic with session persistence and health monitoring, while backend RDMA transport carries latency-sensitive, lossless GPU-to-GPU collective traffic. Mixing these traffic domains on shared load balancing infrastructure creates contention — front-end traffic bursts can trigger PFC pauses that stall RDMA operations, and stateful inspection overhead adds latency to RDMA flows. Separation ensures that each domain operates with the traffic characteristics and forwarding behavior it requires without interference from the other.

## Category

- **Domain:** Load Balancing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Separation method | Physical separation (dedicated devices) or logical separation (dedicated VRFs, VLANs, or network segments) |
| Traffic isolation verification | No shared forwarding path between front-end load-balanced traffic and RDMA transport traffic |
| QoS independence | Separate QoS policies applied to front-end and RDMA domains |
| Failure isolation | A failure in the front-end load balancing domain SHALL NOT impact RDMA transport availability |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates logical or physical separation between front-end load balancing and RDMA transport domains; no shared forwarding path exists; separate QoS policies are applied to each domain; a failure in the front-end load balancing infrastructure does not impact RDMA transport availability.
2. **Partial Compliance:** Vendor separates the domains but shares some infrastructure components (e.g., common management plane or shared uplinks) that could create partial contention or correlated failures.
3. **Non-Compliance:** Front-end load-balanced traffic and RDMA transport traffic share the same forwarding infrastructure and load balancing devices without separation.

## Dependencies

- REQ-TRN-LB-001
- REQ-TRN-LB-009

## References

- `research/topics/lossless-ethernet.md`
- `research/topics/gpu-collective-operations.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
