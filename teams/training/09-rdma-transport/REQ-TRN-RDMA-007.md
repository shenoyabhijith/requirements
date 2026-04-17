# Requirement: REQ-TRN-RDMA-007

## Title

RoCEv2 Transport Support

## Requirement Statement

The network fabric **SHALL** support RDMA over Converged Ethernet version 2 (RoCEv2) on all GPU compute node ports at a minimum of 400 Gbps per port, using UDP destination port 4791 for Layer 3 routable RDMA transport.

## Rationale

Distributed training workloads at 20,000-GPU scale require high-throughput, low-latency RDMA transport for collective operations such as all-reduce and all-gather. RoCEv2 encapsulates RDMA in UDP/IP headers, enabling Layer 3 routing across the datacenter fabric without requiring InfiniBand infrastructure. Standardizing on RoCEv2 across all GPU compute node ports ensures uniform RDMA capability and simplifies fabric-wide QoS, congestion management, and routing configuration.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Transport protocol | RDMA over Converged Ethernet v2 (RoCEv2) per IBTA specification |
| Minimum port speed | 400 Gbps per GPU compute node port |
| UDP destination port | 4791 |
| Layer 3 routability | RoCEv2 traffic SHALL be routable across all fabric tiers (leaf, spine, superspine) without encapsulation changes |
| Port coverage | 100% of GPU compute node-facing ports |
| GRH (Global Route Header) | SHALL be present on all RoCEv2 packets to enable Layer 3 forwarding |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates RoCEv2 transport operating at 400 Gbps or higher on all GPU compute node ports using UDP port 4791; traffic is routable across all fabric tiers; GRH is present on all RDMA packets; RDMA operations (read, write, send) complete successfully across Layer 3 boundaries.
2. **Partial Compliance:** Vendor supports RoCEv2 on GPU compute node ports but at speeds below 400 Gbps, or RoCEv2 is limited to Layer 2 domains and cannot be routed across fabric tiers.
3. **Non-Compliance:** Vendor does not support RoCEv2 on GPU compute node ports, or RDMA transport requires proprietary encapsulation incompatible with standard RoCEv2.

## Dependencies

- REQ-TRN-RDMA-001

## References

- InfiniBand Trade Association (RoCEv2 Specification)
- IETF RFC 768 (User Datagram Protocol)
- `research/topics/nic-hardware-offload.md`
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
