# Requirement: REQ-INF-QOS-007

## Title

Rate Limiting for Background and Bulk Inference Traffic

## Requirement Statement

Background inference or bulk data movement **SHOULD** be rate-limited, shaped, or deprioritized to no more than 20% of shared link bandwidth when necessary to protect critical real-time inference services.

## Rationale

Background operations — batch scoring, model replication, dataset transfers — are necessary but not time-sensitive. If left uncontrolled, they can consume all available bandwidth during off-peak periods and compete with real-time traffic during peak. Rate limiting background traffic to a defined ceiling ensures that real-time inference always has access to the bandwidth it needs, while background operations still make progress within their allocation.

## Category

- **Domain:** Quality of Service
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Background traffic cap | Maximum 20% of shared link bandwidth when real-time inference is active |
| Rate limiting method | Per-class rate limiting or traffic shaping at leaf switch |
| Dynamic adjustment | Background cap MAY be relaxed to 80% during periods when no real-time inference traffic is present |
| Traffic identification | Background traffic identified by DSCP marking per REQ-INF-QOS-002 |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Background traffic is capped at 20% of shared bandwidth when real-time inference is active; rate limiting is applied at leaf switch; background traffic is identified by DSCP.
2. **Partial Compliance:** Background traffic is deprioritized but not rate-limited, or the cap exceeds 20% (up to 30%).
3. **Non-Compliance:** No rate limiting or deprioritization of background traffic, or background traffic can monopolize shared links.

## Dependencies

- REQ-INF-QOS-003
- REQ-INF-QOS-004

## References

- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
