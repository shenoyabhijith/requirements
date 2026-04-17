# Requirement: REQ-INF-PERF-001

## Title

RFC 2544 Per-Switch Forwarding Acceptance Test

## Requirement Statement

Each switch in the network fabric SHALL sustain line-rate forwarding with frame loss not exceeding 0.001% and store-and-forward latency not exceeding 5 µs per hop, verified per RFC 2544 benchmarking methodology across frame sizes of 64 bytes, 1518 bytes, and 9000 bytes.

## Rationale

Per-switch forwarding validation provides the baseline evidence that each network device meets its specified throughput and latency characteristics before cluster-level testing begins. Without per-device RFC 2544 results, fabric-level performance failures cannot be root-caused to individual switches versus traffic patterns or configuration. For inferencing workloads, per-hop latency accumulates across 3–4 fabric hops; a single switch that fails to meet its forwarding specification degrades end-to-end tail latency and time to first token (TTFT) for all inference requests traversing that device.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum frame loss rate | 0.001% at line rate |
| Maximum per-hop store-and-forward latency | 5 µs |
| Test frame sizes | 64 bytes, 1518 bytes, 9000 bytes |
| Benchmarking methodology | RFC 2544 (throughput, latency, frame loss, back-to-back burst) |
| Switch coverage | 100% of leaf and spine switches in the fabric |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides RFC 2544 test results for 100% of fabric switches demonstrating ≤ 0.001% frame loss at line rate and ≤ 5 µs per-hop latency across all three specified frame sizes.
2. **Partial Compliance:** Vendor provides RFC 2544 results for a representative subset of switches (e.g., one per SKU) but not all deployed devices, or results meet the frame loss threshold but latency is measured only at a single frame size.
3. **Non-Compliance:** Vendor cannot provide RFC 2544 test results, reports frame loss exceeding 0.001% at line rate, or reports per-hop latency exceeding 5 µs for any tested frame size.

## Dependencies

- None

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- IETF RFC 2889 — Benchmarking Methodology for LAN Switching Devices
- IEEE 802.3df-2024 — 800GbE PHY and FEC specifications
- `research/topics/performance-testing-acceptance.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
