# Requirement: REQ-INF-PERF-004

## Title

Multi-Tenant Inference Throughput Isolation Acceptance Test

## Requirement Statement

Under concurrent load from a minimum of 4 independent tenant traffic streams each consuming 20% of total frontend bandwidth, per-tenant throughput degradation SHALL NOT exceed 5% relative to each tenant's single-tenant baseline measurement.

## Rationale

Inferencing clusters are routinely operated as multi-tenant environments serving distinct models, customers, or business units over shared network infrastructure. Without explicit isolation testing, a single tenant's traffic burst can cause HOL blocking, queue starvation, or ECMP hash collisions that degrade throughput for all co-located tenants. A 5% degradation ceiling ensures that sharing the fabric does not materially impact the throughput SLAs of any individual tenant, and the 4-tenant / 20%-each test pattern exercises the fabric at 80% aggregate load — a realistic production operating point.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum number of concurrent tenant traffic streams | 4 |
| Per-tenant bandwidth allocation during test | 20% of total frontend aggregate bandwidth |
| Maximum per-tenant throughput degradation vs. single-tenant baseline | 5% |
| Aggregate load during multi-tenant test | 80% of total frontend bandwidth |
| Measurement condition | Steady-state concurrent load, all tenants active simultaneously |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates that per-tenant throughput degradation does not exceed 5% for any of the ≥ 4 concurrent tenant streams under 80% aggregate frontend load, with per-tenant throughput measurements and baseline comparisons provided.
2. **Partial Compliance:** Vendor demonstrates isolation with 2–3 tenant streams but cannot provide results for ≥ 4 concurrent tenants; or per-tenant degradation stays within 10% for all tenants under multi-tenant load.
3. **Non-Compliance:** Vendor cannot provide per-tenant throughput isolation test results, or any tenant stream experiences throughput degradation exceeding 10% relative to its single-tenant baseline under multi-tenant load.

## Dependencies

- REQ-INF-PERF-001
- REQ-INF-PERF-002

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- IETF RFC 2889 (Benchmarking Methodology for LAN Switching Devices (many-to-one patterns))
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-07*
*Last Updated: 2026-04-07*
*Status: Draft*
