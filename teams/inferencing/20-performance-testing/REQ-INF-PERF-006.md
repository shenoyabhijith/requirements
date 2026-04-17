# Requirement: REQ-INF-PERF-006

## Title

Frontend Aggregate Bandwidth Throughput Acceptance Test

## Requirement Statement

The frontend network SHALL sustain aggregate throughput of at least 90% of rated bandwidth under full load with all ECMP paths active, measured using RFC 2544 methodology with a traffic pattern representative of concurrent inference request and response flows.

## Rationale

The frontend network carries all inference request traffic from client-facing load balancers to GPU compute nodes and all response traffic in the reverse direction; inadequate aggregate throughput directly caps the number of simultaneous inference requests the cluster can serve and limits tokens-per-second capacity. Validating at 90% of rated bandwidth with all ECMP paths active confirms both the switching fabric capacity and the ECMP load distribution — a hash polarization problem that concentrates traffic on a subset of paths would cause throughput to fall significantly below 90% even if individual paths are unimpaired.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum aggregate throughput | 90% of rated frontend bandwidth |
| ECMP path condition | All equal-cost paths active during test |
| Traffic pattern | Bidirectional (concurrent request and response flows) |
| Benchmarking methodology | RFC 2544 throughput test |
| Frame loss threshold during throughput test | ≤ 0.001% |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates aggregate frontend throughput ≥ 90% of rated bandwidth with ≤ 0.001% frame loss, all ECMP paths active, using bidirectional RFC 2544 methodology, with per-path utilization distributions showing balanced load.
2. **Partial Compliance:** Vendor demonstrates ≥ 90% aggregate throughput in unidirectional traffic only, or with a subset of ECMP paths active; or achieves 80–89% with all paths active.
3. **Non-Compliance:** Vendor cannot demonstrate RFC 2544 aggregate throughput results, or aggregate throughput falls below 80% of rated bandwidth under full bidirectional load.

## Dependencies

- REQ-INF-PERF-001

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- IETF RFC 2889 (Benchmarking Methodology for LAN Switching Devices)
- `research/topics/performance-testing-acceptance.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
