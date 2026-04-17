# Requirement: REQ-TRN-PERF-018

## Title

Fiber Insertion Loss and Return Loss Acceptance Testing

## Requirement Statement

All fiber links in the production fabric **SHALL** undergo Tier 2 acceptance testing verifying insertion loss and return loss on 100% of links, with results documented per link and compared against the engineered link budget before any traffic-level testing begins.

## Rationale

A fiber link that passes continuity testing may still have excessive loss due to dirty connectors, poor splices, tight bends, or substandard patch cables. If insertion loss exceeds the transceiver's optical budget, the link will operate with reduced margin, leading to intermittent errors under temperature variation or transceiver aging. Measuring insertion loss and return loss on every link before commissioning ensures that the physical plant meets the optical budget assumptions used to design the fabric. Discovering marginal links after traffic-level testing has begun wastes time diagnosing symptoms that trace back to a physical-layer root cause.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Test coverage | 100% of fiber links (leaf-to-spine, spine-to-spine, inter-pod, DCI) |
| Insertion loss measurement | Measured end-to-end at the operating wavelength (850 nm for multimode, 1310 nm for single-mode) |
| Maximum insertion loss | Per engineered link budget; not to exceed transceiver manufacturer's specified receiver sensitivity minus 3 dB margin |
| Return loss measurement | Measured on all single-mode links; minimum 45 dB return loss for UPC connectors, 65 dB for APC connectors |
| Test equipment calibration | Light source and power meter calibrated within the preceding 12 months |
| Documentation | Per-link test results recorded with link ID, measured loss, budget, and pass/fail status |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** 100% of fiber links tested for insertion loss and return loss; all links within engineered budget with 3 dB margin; return loss meets connector-type specification; test equipment is calibrated; per-link results are documented.
2. **Partial Compliance:** Testing covers less than 100% of links (but at least 90%), or some links are within budget but without 3 dB margin, or documentation is incomplete.
3. **Non-Compliance:** Fiber acceptance testing is not performed, or fewer than 90% of links are tested, or links exceeding budget are placed into service without remediation.

## Dependencies

- REQ-TRN-PERF-013

## References

- TIA-568.3-D (Optical Fiber Cabling and Components Standard)
- IEC 61280-4-2 (Fibre-optic communication subsystem test procedures — Part 4-2: Installed cable plant — Single-mode attenuation and ORL measurement)
- IEEE 802.3df (800 Gbps Ethernet)
- `research/topics/800g-optics-cabling.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
