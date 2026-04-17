# Requirement: REQ-TRN-SF-008

## Title

Line-Rate Forwarding Under Full Mesh and Incast for Training Fabric

## Requirement Statement

The switching fabric **SHALL** sustain 100% line-rate forwarding with zero packet loss under a full-mesh traffic pattern, and achieve packet loss not exceeding 0.001% under 128:1 incast with PFC and ECN enabled.

## Rationale

Training workloads generate two distinct worst-case traffic patterns: full-mesh all-to-all communication during all-gather and all-to-all collectives, and severe incast during all-reduce barriers where many flows converge on single egress ports. The fabric must handle both patterns without performance degradation. Full-mesh validates aggregate forwarding capacity and crossbar performance, while incast validates buffer architecture and flow-control effectiveness. Both are critical for maintaining GPU utilization during distributed training at 20,000 GPU scale.

## Category

- **Domain:** Switching Fabric
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Full-mesh forwarding rate | 100% of line rate on all ports |
| Full-mesh packet loss | Zero |
| Incast ratio | 128:1 |
| Incast packet loss | Not exceeding 0.001% with PFC and ECN enabled |
| Test duration | Sustained for at least 60 seconds per pattern |
| Frame size | 9000 bytes (jumbo frames) |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates zero packet loss at line rate under full-mesh traffic and packet loss not exceeding 0.001% under 128:1 incast with PFC and ECN, both sustained for 60 seconds with 9000-byte frames.
2. **Partial Compliance:** Full-mesh performance meets requirements but incast packet loss is between 0.001% and 0.01%, or performance is verified at 64:1 incast but not at 128:1.
3. **Non-Compliance:** Fabric cannot sustain line-rate full-mesh forwarding, or incast packet loss exceeds 0.01%.

## Dependencies

- REQ-TRN-SF-001
- REQ-TRN-SF-002
- REQ-TRN-SF-003

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- IETF RFC 8239 (Data Center Benchmarking Methodology)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
