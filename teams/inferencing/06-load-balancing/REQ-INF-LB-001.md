# Requirement: REQ-INF-LB-001

## Title

Inference API Tail-Latency-Aware Load Balancing

## Requirement Statement

The load balancing solution **SHOULD** use latency-aware or least-outstanding-requests distribution for inference API endpoints. P99 latency variation across backends **SHALL NOT** exceed 20% of the mean P99 latency measured across the backend pool during steady-state operation.

## Rationale

Inference workloads are latency-sensitive and serve real-time user-facing requests where tail latency directly impacts user experience. Standard round-robin or hash-based distribution ignores transient load imbalances caused by variable token-generation lengths, model warm-up, and GPU memory pressure. Latency-aware or least-outstanding-requests algorithms steer new requests away from slow backends, reducing P99 tail latency and ensuring consistent response times. A 20% P99 variance cap prevents individual backends from becoming outliers that degrade the overall service-level objective.

## Category

- **Domain:** Load Balancing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Distribution algorithm | Latency-aware, least-outstanding-requests, or equivalent adaptive algorithm |
| P99 latency variance limit | Shall not exceed 20% of the mean P99 latency across the backend pool |
| Measurement interval | Latency and request-depth metrics sampled at intervals of 1 second or less |
| Health check integration | Backends exceeding a configurable latency threshold shall be deprioritized or removed from active rotation |
| Minimum backend pool size | Algorithm shall function correctly with pools of 2 to 1,000 backends |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates latency-aware or least-outstanding-requests load balancing for inference endpoints with P99 latency variation across backends not exceeding 20% under steady-state load. Latency metrics are sampled at 1-second intervals or less.
2. **Partial Compliance:** Vendor supports adaptive distribution but P99 variation exceeds 20% while remaining below 40%, or latency sampling intervals exceed 1 second but remain below 5 seconds.
3. **Non-Compliance:** Vendor provides only static round-robin or hash-based distribution with no latency or load awareness, or P99 variation across backends exceeds 40%.

## Dependencies

- REQ-TRN-LB-001
- REQ-TRN-LB-002

## References

- RFC 9110 (HTTP Semantics)
- RFC 7230 (Hypertext Transfer Protocol (HTTP/1.1): Message Syntax and Routing)
- `research/topics/external-connectivity-dci.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
