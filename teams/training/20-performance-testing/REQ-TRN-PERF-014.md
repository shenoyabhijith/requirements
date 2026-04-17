# Requirement: REQ-TRN-PERF-014

## Title

Stress and Scale Testing Beyond Baseline Demand

## Requirement Statement

Stress testing **SHALL** measure system behavior at and beyond expected peak demand up to a minimum of 120% of designed capacity, and scale testing **SHALL** validate performance as node count, concurrent flow count, and job size increase from minimum to maximum design values.

## Rationale

Baseline and load testing confirm that the fabric works under expected conditions, but they do not reveal how the system behaves when those conditions are exceeded — which routinely happens during traffic bursts, job scheduling collisions, and failure-induced reconvergence. Stress testing beyond peak demand exposes bottlenecks, buffer exhaustion thresholds, and control-plane limitations that are invisible at normal load. Scale testing reveals non-linear degradation patterns — such as routing table convergence slowdowns or hash polarization at high flow counts — that only appear as the fabric approaches its design limits.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Stress test load levels | 80%, 100%, and 120% of designed peak aggregate throughput |
| Scale test dimensions | Node count (25%, 50%, 75%, 100% of design), concurrent flow count (minimum 10,000 to maximum design), and job size (single-rack to full-fabric) |
| Measurements at each level | Throughput, latency (mean and P99), packet loss rate, ECN marking rate, and PFC pause frame count |
| Degradation threshold | At 120% stress load, throughput degradation SHALL NOT exceed 20% relative to the 100% baseline, and no uncontrolled packet loss or fabric instability is permitted |
| Scale linearity | Throughput SHALL scale to at least 85% of theoretical linear scaling from 25% to 100% of design node count |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates stress testing at 80%, 100%, and 120% of designed peak; at 120% load, throughput degrades by no more than 20% with no uncontrolled packet loss or instability; scale testing confirms at least 85% linear throughput scaling from 25% to 100% of design node count; all measurements (throughput, latency, loss, ECN, PFC) are recorded at each test point.
2. **Partial Compliance:** Vendor performs stress and scale testing but does not reach 120% of peak, or throughput degradation exceeds 20% at overload, or scale testing covers fewer than four node-count increments.
3. **Non-Compliance:** Vendor does not perform stress testing beyond 100% of designed load, or scale testing is not performed at incremental node counts.

## Dependencies

- REQ-TRN-PERF-012
- REQ-TRN-PERF-013

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- `research/topics/performance-testing-acceptance.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
