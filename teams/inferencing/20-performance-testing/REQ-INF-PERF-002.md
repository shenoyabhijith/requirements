# Requirement: REQ-INF-PERF-002

## Title

End-to-End Fabric P99 Latency Acceptance Test

## Requirement Statement

The network fabric SHALL demonstrate end-to-end P99 latency not exceeding 10 µs across a 4-hop path at 70% sustained load, measured using 1-KB request frames representative of inference token-generation traffic.

## Rationale

Switching latency accumulates across each fabric hop between a GPU compute node and the frontend load balancer; a 4-hop path through leaf-spine-spine-leaf represents the worst-case traversal in a standard Clos fabric. P99 latency — not average latency — is the relevant metric for inferencing SLAs because a single slow response in a batch of token-generation requests determines the user-perceived response time. Without a fabric-level P99 latency acceptance threshold, vendors may deliver hardware that meets average latency targets while allowing tail-latency spikes that violate production inferencing SLAs.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum end-to-end P99 latency | 10 µs |
| Fabric path length | 4 hops (leaf → spine → spine → leaf) |
| Sustained load during test | 70% of rated aggregate bandwidth |
| Test frame size | 1 KB (representative of inference token-generation traffic) |
| Measurement points | GPU compute node NIC egress to destination NIC ingress |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides latency measurement results demonstrating P99 ≤ 10 µs across a 4-hop path at 70% sustained load using 1-KB frames, with methodology, tooling, and raw percentile distributions documented.
2. **Partial Compliance:** Vendor demonstrates P99 ≤ 10 µs at lower load levels (e.g., 50%) or for shorter paths (2-hop), but cannot demonstrate compliance at 70% load across a full 4-hop path.
3. **Non-Compliance:** Vendor cannot provide P99 latency measurements across a 4-hop path, or results show P99 latency exceeding 10 µs at 70% sustained load.

## Dependencies

- REQ-INF-PERF-001

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- IETF RFC 8239 (Data Center Benchmarking Methodology)
- `research/topics/performance-testing-acceptance.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
