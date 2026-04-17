# Requirement: REQ-INF-RDMA-004

## Title

Lossless Transport Priority for Inference RDMA with Coexisting Frontend Traffic

## Requirement Statement

The network **SHALL** maintain lossless RDMA transport quality with zero packet loss when inference frontend (HTTP/gRPC) traffic coexists on shared leaf switch uplinks, using traffic class separation to prevent frontend traffic from degrading RDMA performance.

## Rationale

Inference deployments commonly share leaf switch uplinks between GPU-to-GPU RDMA traffic and frontend request traffic (HTTP/gRPC from load balancers and API gateways). Without explicit traffic class separation, bursty frontend traffic can consume shared buffer space, trigger Priority Flow Control pauses on RDMA queues, or cause RDMA packet drops. Any packet loss on RDMA queues introduces retransmissions that stall tensor-parallel computation and increase tail latency. Strict traffic class isolation ensures that frontend load spikes do not compromise the lossless guarantees required by RDMA transport.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| RDMA traffic class | Dedicated lossless traffic class with PFC enabled |
| Frontend traffic class | Separate lossy traffic class, PFC disabled |
| Minimum distinct traffic classes on shared uplinks | 2 (RDMA lossless and frontend lossy) |
| RDMA packet loss rate with coexisting frontend traffic | 0% under all load conditions up to link capacity |
| PFC storm protection | PFC watchdog or equivalent mechanism shall prevent PFC deadlocks |
| Frontend traffic impact on RDMA latency | Shall not increase RDMA P99 latency by more than 10% compared to RDMA-only baseline |
| Buffer allocation | Dedicated buffer reservation for RDMA traffic class; frontend traffic shall not consume RDMA buffer space |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates zero RDMA packet loss and less than 10% P99 latency increase when frontend traffic simultaneously drives shared uplinks to 80% utilization, with documented traffic class configuration and buffer allocation.
2. **Partial Compliance:** Vendor achieves zero packet loss but RDMA P99 latency increase is between 10% and 20% under the coexistence scenario, or the solution requires separate physical uplinks rather than traffic class separation.
3. **Non-Compliance:** Any RDMA packet loss is observed when frontend traffic coexists on shared uplinks, or vendor cannot demonstrate traffic class separation on shared infrastructure.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-TRN-RDMA-005

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- IETF RFC 3168 (Explicit Congestion Notification)
- `research/topics/qos-traffic-classification.md`
- `research/topics/lossless-ethernet.md`
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Claude Code Draft*  
*Team: Inferencing*  
*Date Created: 2026-04-13*  
*Last Updated: 2026-04-13*  
*Status: Draft*
