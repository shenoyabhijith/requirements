# Requirement: REQ-INF-SF-010

## Title

Store-and-Forward Fallback Latency for Inferencing Fabric

## Requirement Statement

The switching fabric **SHOULD** limit store-and-forward fallback latency to no more than 5 microseconds per hop when processing 9000-byte frames at 400 Gbps or above in scenarios where cut-through forwarding is unavailable.

## Rationale

While cut-through forwarding is the primary mode for AI fabric switches, certain conditions such as speed mismatch between ingress and egress ports, FEC error correction on corrupted frames, or ACL processing may force a fallback to store-and-forward mode. At 400 Gbps, serialization delay for a 9000-byte frame is approximately 0.18 microseconds, but total store-and-forward latency includes switch pipeline processing, bringing the total to 2-5 microseconds per hop — an order of magnitude higher than the sub-microsecond cut-through latency. Bounding this fallback latency ensures that even degraded-mode operation does not excessively impact inference tail latency across the multi-hop fabric.

## Category

- **Domain:** Switching Fabric
- **Priority:** Medium
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum store-and-forward latency per hop | 5 microseconds |
| Frame size | 9000 bytes |
| Minimum port speed | 400 Gbps |
| Applicable conditions | Speed mismatch, FEC error recovery, ACL processing |
| End-to-end impact (3-hop path, worst case) | Not exceeding 15 microseconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates store-and-forward latency of 5 microseconds or less per hop with 9000-byte frames at 400 Gbps or above under conditions where cut-through is unavailable, with documented conditions that trigger store-and-forward fallback.
2. **Partial Compliance:** Store-and-forward latency is between 5 and 8 microseconds per hop, or the conditions triggering fallback are not fully documented.
3. **Non-Compliance:** Store-and-forward latency exceeds 8 microseconds per hop with 9000-byte frames at 400 Gbps, or the switch does not support graceful fallback from cut-through to store-and-forward.

## Dependencies

- REQ-INF-SF-003

## References

- IEEE 802.3df-2024 (800 Gigabit Ethernet)
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-06*
*Last Updated: 2026-04-06*
*Status: Draft*
