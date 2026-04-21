# Requirement: REQ-TRN-AUTO-003

## Title

Continuous Configuration Drift Detection with Remediation Policy

## Requirement Statement

The network automation platform **SHALL** continuously compare the running configuration of every leaf and spine switch in the backend training fabric against the Git-committed baseline and detect any divergence within 5 minutes, and **SHALL** support operator-configurable remediation modes of alert-only or automatic revert per-fabric-tier.

## Rationale

At 20,000-GPU scale, configuration drift on a single spine switch is invisible until collective operations slow down for jobs whose traffic traverses that switch, and manual audits cannot keep pace with the number of devices and the frequency of changes. Continuous detection is the only scalable control that catches drift before it degrades a running job. Configurable remediation lets the team choose alert-only during early rollout (when auto-revert risks disrupting legitimate emergency fixes) and tighten to automatic revert once operational confidence is established.

## Category

- **Domain:** Network Automation
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Detection scope | 100% of leaf and spine switches in the backend training fabric |
| Detection latency | 5 minutes or less from divergence to structured alert |
| Remediation modes | Operator-configurable per fabric tier: alert-only or automatic revert |
| Baseline source | Git-committed vendor-neutral configuration per REQ-TRN-AUTO-001 and equivalent |
| Alert channel | Structured event to the network management system with affected device identifier and diff |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates continuous drift detection across all leaf and spine switches with 5-minute-or-less detection latency and both alert-only and auto-revert remediation modes configurable per tier.
2. **Partial Compliance:** Vendor provides drift detection but latency exceeds 5 minutes, coverage is limited to a subset of tiers, or only one remediation mode is available.
3. **Non-Compliance:** Vendor provides no continuous drift detection; configuration integrity can only be verified through manual audit.

## Dependencies

- REQ-TRN-AUTO-001

## References

- RFC 6241 (NETCONF)
- OpenConfig gNMI Specification
- RFC 9232 (Network Telemetry Framework)
- `research/topics/network-automation-intent.md`

---

*Author: Dave Perez*
*Team: Training*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
