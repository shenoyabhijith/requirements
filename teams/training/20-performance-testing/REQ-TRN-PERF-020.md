# Requirement: REQ-TRN-PERF-020

## Title

Fiber Connector Endface Inspection Before Mating

## Requirement Statement

All fiber connector endfaces **SHALL** be inspected using a fiber inspection microscope and verified clean per IEC 61300-3-35 before mating, with 100% of connectors inspected at initial installation and after any disconnection event.

## Rationale

Contaminated fiber endfaces are the leading cause of optical link problems in data centers. A single particle of dust on a connector core can increase insertion loss by several dB, cause back-reflections that degrade signal quality, and permanently damage the endface when connectors are mated under spring pressure. At 400G and 800G line rates with PAM4 modulation, optical margin is tight — even minor contamination that would be tolerable at lower speeds can cause link flaps, elevated FEC errors, or complete link failure. Inspecting every connector before mating prevents contamination-related issues from entering the production fabric.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Inspection coverage | 100% of fiber connector endfaces at initial installation |
| Re-inspection trigger | After any disconnection, reconnection, or patch cable change |
| Inspection tool | Fiber inspection microscope (200x or greater magnification) or automated endface inspection probe |
| Acceptance criteria | Pass per IEC 61300-3-35 (no scratches, defects, or contamination in Zone A core area) |
| Cleaning protocol | Failed connectors cleaned with dry or wet cleaning method and re-inspected before mating |
| Documentation | Inspection result (pass/fail) recorded per connector with connector ID and date |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** 100% of connectors inspected before initial mating; acceptance per IEC 61300-3-35; failed connectors cleaned and re-inspected; results documented per connector; re-inspection after any disconnection.
2. **Partial Compliance:** Inspection covers less than 100% (but at least 80%), or acceptance criteria are applied but not per IEC 61300-3-35, or re-inspection after disconnection is not enforced.
3. **Non-Compliance:** Connector inspection is not performed, or connectors are mated without inspection, or contaminated connectors are knowingly placed into service.

## Dependencies

- REQ-TRN-PERF-018

## References

- IEC 61300-3-35 (Fibre optic interconnecting devices and passive components — Endface visual inspection)
- TIA-568.3-D (Optical Fiber Cabling and Components Standard)
- `research/topics/800g-optics-cabling.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
