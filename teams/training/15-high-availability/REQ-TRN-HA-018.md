# Requirement: REQ-TRN-HA-018

## Title

In-Service Software Upgrade Capability

## Requirement Statement

Network devices **SHALL** support In-Service Software Upgrade (ISSU) or equivalent hitless upgrade capability, with traffic loss during a planned software upgrade not exceeding 50 milliseconds on any individual flow.

## Rationale

A 20,000-GPU fabric requires regular software updates for security patches, bug fixes, and feature additions. If each upgrade requires a maintenance window with device reload, the fabric is partially down for hours as devices are upgraded sequentially. ISSU — or equivalent mechanisms such as non-stop forwarding with graceful restart during upgrade — enables software updates with minimal traffic disruption, eliminating the need for extended maintenance windows and reducing the risk that training jobs must be paused or inference services degraded during routine maintenance.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum traffic loss during upgrade | 50 milliseconds per flow |
| Upgrade scope | Network operating system, ASIC microcode, and management plane software |
| Forwarding continuity | Data plane continues forwarding during control plane upgrade |
| BGP session preservation | BGP sessions maintained via graceful restart during upgrade |
| Rollback capability | Automatic rollback to previous software version within 60 seconds if upgrade fails |
| Platform coverage | ISSU supported on all spine and leaf switch platforms |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** ISSU or equivalent supported on all spine and leaf platforms; traffic loss during upgrade does not exceed 50 milliseconds; BGP sessions are preserved; automatic rollback within 60 seconds is available.
2. **Partial Compliance:** ISSU is supported on some platforms but not all, or traffic loss exceeds 50 milliseconds (up to 1 second), or rollback is manual.
3. **Non-Compliance:** No ISSU capability; software upgrades require device reload with full traffic disruption.

## Dependencies

- REQ-TRN-HA-011

## References

- IETF RFC 4724 — Graceful Restart Mechanism for BGP
- RFC 5880 — Bidirectional Forwarding Detection (BFD)
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
