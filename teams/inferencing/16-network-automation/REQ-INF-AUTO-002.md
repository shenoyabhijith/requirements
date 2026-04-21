# Requirement: REQ-INF-AUTO-002

## Title

Pre-Change Validation Pipeline with Syntax and Policy Dry-Run

## Requirement Statement

The network automation platform **SHALL** provide a pre-change validation pipeline that performs syntax checking, semantic policy compliance checks covering DSCP-to-queue uniformity, BGP peer sanity, and access control list correctness, and impact-scope analysis on every proposed configuration change, rejecting non-compliant change sets in 60 seconds or less for changes targeting up to 50 switches before any configuration reaches a production switch.

## Rationale

A single malformed DSCP-to-queue mapping silently reclassifies RDMA inference traffic into a lossy best-effort queue and degrades time-to-first-token for every user whose request traverses the affected switch, and misconfigured BGP peering or access control lists can black-hole inference requests outright. Catching these defects pre-merge is orders of magnitude cheaper than catching them in production from user-visible latency complaints. A bounded validation latency keeps developer feedback loops tight enough that the pipeline is actually used rather than bypassed.

## Category

- **Domain:** Network Automation
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Validation scope | Syntax, semantic policy (QoS, BGP, ACL), and impact-scope analysis |
| Validation latency | 60 seconds or less for change sets touching up to 50 switches |
| Pipeline enforcement | Non-compliant change sets blocked from deployment; override requires a recorded approval |
| Policy library | Machine-readable policies covering at minimum DSCP-to-queue uniformity, BGP peer sanity, and ACL correctness |
| Integration | Triggered automatically on every pull request or change proposal |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates a continuous-integration-style pipeline that runs syntax, semantic, and impact checks on a representative 50-switch change and returns a pass or fail result with diagnostic detail in 60 seconds or less; non-compliant changes cannot advance to deployment without a recorded override.
2. **Partial Compliance:** Vendor provides syntax-only validation without semantic policy checks, validation exceeds 60 seconds, or overrides are silent and not recorded.
3. **Non-Compliance:** Vendor provides no pre-change validation, or validation is advisory-only with no enforcement.

## Dependencies

- REQ-INF-AUTO-001

## References

- RFC 6241 (NETCONF candidate and commit model)
- OpenConfig gNMI Specification
- `research/topics/network-automation-intent.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Dave Perez*
*Team: Inferencing*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
