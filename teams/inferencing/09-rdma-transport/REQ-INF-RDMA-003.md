# Requirement: REQ-INF-RDMA-003

## Title

RDMA Connection Scaling for Multi-Tenant Inference

## Requirement Statement

The RDMA transport **SHALL** support a minimum of 50,000 concurrent queue pairs per GPU compute node to serve multiple tenants and model instances simultaneously without connection exhaustion or performance degradation.

## Rationale

Multi-tenant inference deployments run many model instances concurrently on each GPU compute node, with each instance maintaining RDMA queue pairs to peer nodes for tensor parallelism, KV-cache exchange, and model weight distribution. As tenant count and model diversity increase, the number of active RDMA connections grows rapidly. If the network or NIC infrastructure cannot sustain at least 50,000 concurrent queue pairs per node, connection exhaustion forces queueing or connection teardown and re-establishment, introducing latency spikes that violate inference SLAs.

## Category

- **Domain:** RDMA Transport
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum concurrent queue pairs per GPU compute node | 50,000 |
| Performance degradation threshold | Shall not exceed 5% increase in P99 RDMA latency at 50,000 active queue pairs compared to 1,000 active queue pairs |
| Connection setup rate | Minimum 1,000 new queue pairs per second per GPU compute node |
| Memory overhead per queue pair | Vendor shall document memory consumption per queue pair |
| Multi-tenant isolation | Queue pairs from different tenants shall not cause head-of-line blocking |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates 50,000 concurrent RDMA queue pairs on a single GPU compute node with P99 latency increase of 5% or less compared to a 1,000 queue pair baseline, and documents per-queue-pair memory overhead.
2. **Partial Compliance:** Vendor supports 25,000 to 49,999 concurrent queue pairs with acceptable latency, or meets the 50,000 target but with latency degradation between 5% and 10%.
3. **Non-Compliance:** Vendor supports fewer than 25,000 concurrent queue pairs per GPU compute node, or latency degradation exceeds 10% at the required scale.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-INF-RDMA-004

## References

- InfiniBand Trade Association (RoCEv2 Specification)
- `research/topics/multi-tenant-gpu-networking.md`
- `research/topics/nic-hardware-offload.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*  
*Team: Inferencing*  
*Date Created: 2026-04-13*  
*Last Updated: 2026-04-13*  
*Status: Draft*
