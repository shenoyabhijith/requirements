# Requirement: REQ-INF-PERF-016

## Title

Inference Model Loading Performance Test

## Requirement Statement

Acceptance testing **SHALL** include a model loading performance test that validates the fabric can sustain the burst traffic pattern generated when large inference models (minimum 70 billion parameters) are loaded onto GPU memory across the fabric, with model loading completing within the designed time budget.

## Rationale

Loading a large inference model (70B+ parameters) from storage to GPU memory generates a sustained burst of hundreds of gigabytes of data flowing from storage nodes to GPU compute nodes. This burst pattern is fundamentally different from steady-state inference request traffic — it is high-bandwidth, unidirectional, and creates temporary incast at the GPU compute nodes. If the fabric cannot sustain this burst without packet loss or excessive congestion, model loading takes longer than expected, delaying service startup and scaling events. Testing this pattern validates that the fabric handles the transition from idle to serving without degrading other active inference services.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Model size | Minimum 70 billion parameters (~140 GB at FP16) |
| Loading topology | Storage nodes to GPU compute nodes across the leaf-spine fabric |
| Concurrent loads | At least 4 model loading operations running simultaneously |
| Success criteria | Model loading completes within the designed time budget (documented per model size) |
| Impact on active services | P99 latency of concurrent active inference services SHALL NOT degrade more than 20% during model loading |
| Measurements | Loading throughput (GB/s), loading duration, PFC/ECN activity, and concurrent service latency |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Model loading test conducted with 70B+ parameter model; at least 4 concurrent loads; loading completes within time budget; active service P99 latency degrades by no more than 20%; measurements documented.
2. **Partial Compliance:** Testing conducted with smaller models (under 70B), or fewer than 4 concurrent loads, or active service impact exceeds 20% (up to 30%).
3. **Non-Compliance:** No model loading performance test is conducted, or model loading causes active service degradation exceeding 30%.

## Dependencies

- REQ-INF-PERF-001
- REQ-INF-PERF-006

## References

- IETF RFC 2544 (Benchmarking Methodology for Network Interconnect Devices)
- `research/topics/performance-testing-acceptance.md`
- `research/topics/gpu-collective-operations.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
