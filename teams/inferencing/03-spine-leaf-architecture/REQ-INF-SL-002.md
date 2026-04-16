# Requirement: REQ-INF-SL-002

## Title

Horizontal Scale-Out Capacity from 20,000 to 30,000 GPUs

## Requirement Statement

The inference spine-leaf architecture **SHALL** support horizontal scale-out as inference demand increases from 20,000 GPUs to 30,000 GPUs without requiring replacement of existing spine or leaf switches.

## Rationale

Inference demand is expected to grow as new models are deployed and serving throughput requirements increase. The fabric must accommodate a 50% increase in GPU count through addition of new leaf pods and spine capacity rather than a forklift upgrade. Designing for scale-out from the initial deployment protects capital investment and avoids extended outages during expansion.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial GPU scale | 20,000 GPUs |
| Target GPU scale | 30,000 GPUs (minimum 50% growth) |
| Scale-out method | Addition of leaf pods, spine uplinks, and GPU compute nodes |
| Existing infrastructure impact | No replacement of deployed spine or leaf switches |
| Spine port reservation for growth | Minimum 30% of spine ports reserved at initial deployment |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a fabric design that supports 30,000 GPUs through incremental addition of leaf pods and spine uplinks, with documentation showing reserved spine ports and a validated growth plan.
2. **Partial Compliance:** Vendor supports growth to 25,000–29,999 GPUs without switch replacement, or requires minor spine reconfiguration during expansion.
3. **Non-Compliance:** Vendor design cannot grow beyond 20,000 GPUs without replacing existing spine or leaf switches.

## Dependencies

- None

## References

- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
