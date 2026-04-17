# Requirement: REQ-INF-CG-006

## Title

Mixed Traffic Condition Awareness

## Requirement Statement

The design **SHOULD** account for mixed traffic conditions including interactive inference, batch inference, storage access, telemetry, and management traffic, with congestion parameters tuned for the expected traffic mix rather than single-class assumptions.

## Rationale

Inference environments generate a diverse traffic mix — real-time API requests, batch processing jobs, model loading from storage, telemetry export, and management polling. Each traffic type has different burst characteristics, flow sizes, and latency tolerances. Congestion parameters (ECN thresholds, queue weights, buffer allocations) tuned for a single traffic type will underperform when the real traffic mix is present. The design must account for the combined behavior of all traffic types at their expected ratios.

## Category

- **Domain:** Congestion Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Traffic types modeled | Interactive inference, batch inference, storage, telemetry, management — minimum 5 classes |
| Traffic mix documentation | Expected ratio of each traffic type documented as percentage of aggregate bandwidth |
| Parameter tuning | ECN thresholds, queue weights, and buffer allocations set based on the documented mix, not single-class assumptions |
| Validation | Congestion behavior validated under the documented mixed traffic profile |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Expected traffic mix is documented with at least 5 classes; congestion parameters are tuned for the documented mix; behavior is validated under mixed traffic conditions.
2. **Partial Compliance:** Traffic mix is documented but congestion parameters are tuned for a single dominant class, or validation uses single-class traffic only.
3. **Non-Compliance:** No traffic mix analysis is performed, or congestion parameters use vendor defaults without workload tuning.

## Dependencies

- REQ-INF-CG-004

## References

- `research/topics/qos-traffic-classification.md`
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
