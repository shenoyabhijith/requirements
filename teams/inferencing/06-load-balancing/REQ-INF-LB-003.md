# Requirement: REQ-INF-LB-003

## Title

Per-Client Rate Limiting for Inference Endpoints

## Requirement Statement

The load balancing solution **SHOULD** support per-client or per-API-key rate limiting on inference-facing load balancers with a minimum of 10,000 distinct rate-limit policies enforced concurrently.

## Rationale

Inference endpoints are exposed to multiple tenants, applications, and API consumers, each with different usage quotas and service-level agreements. Without per-client rate limiting at the load balancer layer, a single misbehaving or high-volume client can consume disproportionate GPU inference capacity, causing latency spikes and request drops for other consumers. Enforcing rate limits as close to the network edge as possible protects backend GPU resources and ensures fair access. At the scale of a 20,000-GPU deployment, the number of distinct API consumers can be large, requiring at least 10,000 concurrent rate-limit policies.

## Category

- **Domain:** Load Balancing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Rate-limit granularity | Per source IP, per API key, or per client certificate identity |
| Concurrent rate-limit policies | Minimum 10,000 distinct policies enforced simultaneously |
| Rate-limit actions | Configurable actions including reject (HTTP 429), queue, or deprioritize |
| Rate-limit precision | Token bucket or leaky bucket algorithm with configurable burst allowance |
| Policy update latency | Rate-limit policy changes applied within 5 seconds without disrupting existing connections |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates per-client or per-API-key rate limiting with at least 10,000 concurrent policies, configurable rate-limit actions, and policy updates applied within 5 seconds.
2. **Partial Compliance:** Vendor supports per-client rate limiting but with fewer than 10,000 concurrent policies (minimum 1,000), or policy updates require more than 5 seconds but less than 30 seconds.
3. **Non-Compliance:** Vendor does not support per-client rate limiting on inference-facing load balancers, or only supports a single global rate limit applied uniformly to all clients.

## Dependencies

- REQ-TRN-LB-001

## References

- RFC 6585 (Additional HTTP Status Codes (429 Too Many Requests))
- RFC 9110 (HTTP Semantics)
- IETF draft-ietf-httpapi-ratelimit-headers (RateLimit Header Fields for HTTP)
- `research/topics/external-connectivity-dci.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
