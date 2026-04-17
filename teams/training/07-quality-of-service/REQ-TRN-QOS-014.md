# Requirement: REQ-TRN-QOS-014

## Title

Controlled Validation of QoS Policy Changes

## Requirement Statement

Changes to QoS policies **SHALL** undergo controlled validation in a non-production environment or on an isolated subset of production devices prior to full production deployment.

## Rationale

A QoS policy change — such as adjusting DWRR weights, modifying ECN thresholds, or reassigning a traffic class to a different queue — affects every flow traversing the modified device. An untested change that inadvertently moves RDMA traffic to a lossy queue or disables PFC on the lossless class can cause immediate, widespread training job failures across the entire fabric. Controlled validation on a non-production environment or isolated production subset catches these errors before they reach full deployment.

## Category

- **Domain:** Quality of Service
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Validation environment | Non-production lab, staging environment, or isolated production subset (canary deployment) |
| Validation scope | Changed parameters tested under representative traffic load before full rollout |
| Rollback capability | Ability to revert to previous QoS policy within 60 seconds if validation fails |
| Change documentation | Each QoS change documented with: previous value, new value, justification, validation result, and approval |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** QoS policy changes are validated in a non-production or isolated environment before full deployment; validation includes representative traffic load; rollback is available within 60 seconds; changes are documented with justification and validation results.
2. **Partial Compliance:** Changes are validated but without representative load, or rollback exceeds 60 seconds, or documentation is incomplete.
3. **Non-Compliance:** QoS policy changes are deployed directly to production without prior validation, or no rollback mechanism exists.

## Dependencies

- REQ-TRN-QOS-012

## References

- `research/topics/qos-traffic-classification.md`
- `research/topics/network-automation-intent.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
