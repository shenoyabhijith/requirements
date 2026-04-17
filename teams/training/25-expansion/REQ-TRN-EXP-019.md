# Requirement: REQ-TRN-EXP-019

## Title

Construction Near Live Training Controlled to Minimize Accidental Outage Risk

## Requirement Statement

All construction activities within 20 meters of live training infrastructure **SHALL** be subject to a controlled work permit process that includes risk assessment, scope definition, rollback procedures, and operations team notification at least 24 hours in advance.

## Rationale

Training clusters are sensitive to accidental power interruption, cable disturbance, and environmental changes caused by nearby construction. A single accidental cable pull or breaker trip can halt a multi-thousand-GPU distributed training job, wasting hours of compute time and requiring job restart from the last checkpoint. Controlled work permits ensure that every activity near live training infrastructure is evaluated, communicated, and supervised.

## Category

- **Domain:** Expansion
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Control zone radius | 20 meters from any live training infrastructure |
| Advance notification | Minimum 24 hours written notification to operations team before controlled work begins |
| Permit contents | Risk assessment, scope of work, duration estimate, rollback procedure, and responsible person |
| Supervision requirement | All controlled work **SHALL** be supervised by a designated responsible person present on site |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates a controlled work permit process for all construction within 20 meters of live training infrastructure, with 24-hour advance notification, complete permit documentation, and on-site supervision.
2. **Partial Compliance:** Vendor has a work permit process but does not enforce the 20-meter control zone or 24-hour notification requirement.
3. **Non-Compliance:** Vendor has no controlled work permit process for construction near live training infrastructure.

## Dependencies

- REQ-TRN-EXP-008
- REQ-TRN-EXP-016

## References

- OSHA 29 CFR 1926 (Safety and Health Regulations for Construction)
- NFPA 70E (Standard for Electrical Safety in the Workplace)

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-17*
*Last Updated: 2026-04-17*
*Status: Draft*
