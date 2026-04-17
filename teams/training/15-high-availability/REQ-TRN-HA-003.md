# Requirement: REQ-TRN-HA-003

## Title

Multi-Spine Uplink Resilience for Leaf Switches

## Requirement Statement

Each leaf switch serving training nodes **SHALL** uplink to a minimum of 4 spine switches such that the failure of any single spine switch does not isolate a training node or training pod, with ECMP rebalancing completing within 50 milliseconds.

## Rationale

In a Clos fabric, leaf switches connect to spine switches to reach the rest of the network. If a leaf switch uplinks to only one spine, that spine becomes a single point of failure for all nodes behind that leaf. At 20,000-GPU scale with 64 or more spine switches, each leaf must connect to enough spines that losing any one spine only reduces available bandwidth rather than causing isolation. This ensures training pods remain reachable and collective operations continue with reduced but functional bandwidth.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spine connections per leaf | Each leaf switch SHALL uplink to a minimum of 4 spine switches or the full spine count, whichever is greater |
| Single spine failure impact | Loss of any single spine switch SHALL NOT isolate any leaf switch, training node, or training pod |
| Bandwidth reduction per spine loss | Maximum bandwidth reduction per leaf SHALL NOT exceed 1/N where N is the number of spine uplinks |
| ECMP rebalancing | Traffic SHALL rebalance across surviving spine paths within 50 milliseconds of spine failure |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Every leaf switch uplinks to at least 4 spine switches (or the full spine count); loss of any single spine does not isolate any node or pod; bandwidth reduction is bounded to 1/N; ECMP rebalances within 50 milliseconds.
2. **Partial Compliance:** Leaf switches uplink to multiple spines but some leaf switches connect to fewer than 4, or rebalancing exceeds 50 milliseconds.
3. **Non-Compliance:** Any leaf switch uplinks to a single spine switch, or the failure of one spine switch isolates one or more training nodes.

## Dependencies

- REQ-TRN-HA-001

## References

- RFC 7938 (Use of BGP in Large-Scale Data Centers)
- RFC 2992 (Analysis of an Equal-Cost Multi-Path Algorithm)
- RFC 5880 (Bidirectional Forwarding Detection (BFD))
- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
