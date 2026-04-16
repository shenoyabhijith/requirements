# Requirement: REQ-TRN-SL-024

## Title

Modular Scale-Out Without Disruption to Existing Pods

## Requirement Statement

The training network **SHALL** support modular scale-out from 20,000 GPUs to 30,000 GPUs without renumbering or reconfiguring existing pods.

## Rationale

AI training clusters grow in response to model complexity and competitive timelines. Requiring renumbering or reconfiguration of existing pods during expansion introduces risk of misconfiguration, forces maintenance windows, and disrupts running training jobs. A modular scale-out design allows new pods to be added as independent units that integrate into the existing fabric without modifying production infrastructure.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial GPU count | 20,000 GPUs |
| Target GPU count | 30,000 GPUs (50% growth) |
| Address space preservation | Existing pod IP addressing shall remain unchanged during expansion |
| Configuration impact | Zero changes to existing pod switch configurations during scale-out |
| Fabric tier support | Design shall accommodate two-tier or three-tier Clos as needed at target scale |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates a scale-out design from 20,000 to 30,000 GPUs where existing pod configurations, IP addressing, and routing adjacencies remain unchanged during and after expansion.
2. **Partial Compliance:** Vendor supports scale-out to 30,000 GPUs with minor, documented configuration changes to existing pods that do not require a maintenance window or traffic disruption.
3. **Non-Compliance:** Scale-out to 30,000 GPUs requires renumbering, reconfiguration, or downtime of existing pods.

## Dependencies

- None

## References

- `research/topics/spine-leaf-fabric-design.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
