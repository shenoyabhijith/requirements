# Requirement: REQ-TRN-PWR-013

## Title

Power Quality, Harmonics, and Transient Management for Dense GPU Environments

## Requirement Statement

The electrical distribution system **SHALL** maintain power quality within IEEE Std 519 harmonic distortion limits (total harmonic distortion of voltage not to exceed 5% at the point of common coupling) and **SHALL** provide transient voltage surge suppression at each distribution tier to protect dense GPU compute equipment from voltage sags, swells, and transients that exceed ±10% of nominal voltage.

## Rationale

Dense GPU compute nodes with high-efficiency switch-mode power supplies draw non-linear currents that generate harmonics. These harmonics can cause overheating of transformers and neutral conductors, nuisance breaker trips, and interference with sensitive control systems. Voltage transients from utility switching, lightning, or large load steps can cause GPU node resets and data corruption. Proactive power quality management prevents these failure modes.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Total harmonic distortion of voltage (THDv) | Not to exceed 5% at point of common coupling per IEEE Std 519 |
| Individual harmonic distortion of voltage | Not to exceed 3% for any single harmonic per IEEE Std 519 |
| Voltage regulation | ±10% of nominal under all load conditions |
| Transient voltage surge suppression (TVSS) | Installed at utility entrance, distribution switchboards, and rack PDUs |
| Neutral conductor sizing | 200% of phase conductor ampacity for circuits serving non-linear loads |
| K-rated transformers | K-13 or higher rating for transformers serving GPU compute loads |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates IEEE Std 519 compliance through power quality analysis, provides TVSS at all three distribution tiers, sizes neutral conductors at 200% for non-linear loads, and specifies K-13 or higher rated transformers for GPU circuits.
2. **Partial Compliance:** Vendor addresses harmonics and transients but does not provide TVSS at all distribution tiers, or neutral conductor sizing is less than 200%.
3. **Non-Compliance:** Vendor does not address power quality, harmonics, or transient protection in the design, or THDv exceeds 5% at the point of common coupling.

## Dependencies

- REQ-TRN-PWR-008
- REQ-TRN-PWR-016

## References

- IEEE Std 519, Standard for Harmonic Control in Electric Power Systems
- IEEE Std 1100, Recommended Practice for Powering and Grounding Electronic Equipment (Emerald Book)
- IEEE Std C62.41, Recommended Practice on Surge Voltages in AC Power Circuits
- NFPA 70, National Electrical Code

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
