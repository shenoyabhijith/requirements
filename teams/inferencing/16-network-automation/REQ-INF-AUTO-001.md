# Requirement: REQ-INF-AUTO-001

## Title

Git-Backed Configuration Source of Truth with Drift Detection

## Requirement Statement

The network infrastructure **SHALL** render 100% of switch running configuration from vendor-neutral, version-controlled source files stored in a Git repository, and the automation platform **SHALL** detect and report any divergence between running configuration and the committed source within 5 minutes of occurrence.

## Rationale

Inference services deploy model and traffic-shifting changes on a weekly or faster cadence, so a single untracked CLI change on one leaf switch can silently reclassify RDMA inference flows into a best-effort queue and degrade time-to-first-token for every user whose traffic traverses that switch. A Git-based source of truth makes every change reviewable, auditable, and reversible, while continuous drift detection ensures that manual or emergency edits are not permanently retained without review. Without this control, configuration drift accumulates until a fabric-wide event exposes it.

## Category

- **Domain:** Network Automation
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Source of truth | Version-controlled repository (Git) with reviewable pull-request workflow |
| Configuration format | Vendor-neutral structured data (YAML or JSON) rendered into device-specific configuration |
| Switch coverage | 100% of leaf and spine switches in the backend inference fabric |
| Drift detection interval | 5 minutes or less between running-configuration snapshot and baseline comparison |
| Drift reporting | Structured event emitted to the network management system on every divergence |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates an automation platform that renders running configuration for all leaf and spine switches from a Git-controlled source and raises a structured drift event within 5 minutes when a switch running configuration is modified outside the pipeline.
2. **Partial Compliance:** Vendor provides Git-based configuration rendering but drift detection is manual-only, exceeds 5 minutes, or covers only a subset of switch tiers.
3. **Non-Compliance:** Vendor relies on device-local configuration storage as the source of truth, or provides no mechanism to detect divergence from a baseline.

## Dependencies

- None

## References

- RFC 6241 (NETCONF)
- RFC 8040 (RESTCONF)
- RFC 7950 (YANG 1.1)
- OpenConfig gNMI Specification
- `research/topics/network-automation-intent.md`

---

*Author: Dave Perez*
*Team: Inferencing*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
