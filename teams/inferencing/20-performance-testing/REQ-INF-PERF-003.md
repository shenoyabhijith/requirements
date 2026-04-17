# Requirement: REQ-INF-PERF-003

## Title

Network Contribution to Time-to-First-Token Latency Budget

## Requirement Statement

The network infrastructure's contribution to time to first token (TTFT) SHALL NOT exceed 500 µs at P99, measured as the one-way network transit latency from GPU compute node NIC egress to the frontend load balancer ingress under production inference load.

## Rationale

Time to first token is the primary user-facing latency metric for LLM inferencing services; it determines perceived responsiveness for interactive applications such as chat assistants and code completion tools. The network is one of several contributors to the total TTFT budget alongside model prefill compute and batching overhead. Making the network's share of that budget explicit and testable prevents vendors from delivering a network that meets per-switch benchmarks but introduces latency that consumes the TTFT budget allocated to compute. At P99, this threshold ensures that the slowest 1 in 100 inference requests — not just the average — receives acceptable network service.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum network TTFT contribution at P99 | 500 µs |
| Measurement point (egress) | GPU compute node NIC output |
| Measurement point (ingress) | Frontend load balancer network interface |
| Load condition during test | Production inference load (active request queue) |
| Latency type | One-way network transit latency |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides timestamped measurement results demonstrating one-way network transit latency P99 ≤ 500 µs from GPU compute node NIC egress to frontend load balancer ingress under production inference load, with methodology and tooling documented.
2. **Partial Compliance:** Vendor demonstrates P99 ≤ 500 µs under reduced load (e.g., 50% of production request rate) or with a shorter measurement path (single hop only), but cannot demonstrate compliance under full production load.
3. **Non-Compliance:** Vendor cannot provide one-way transit latency measurements scoped to the network path, or results show P99 network contribution exceeding 500 µs under production inference load.

## Dependencies

- REQ-INF-PERF-002

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- IETF RFC 8239 — Data Center Benchmarking Methodology
- `research/topics/performance-testing-acceptance.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
