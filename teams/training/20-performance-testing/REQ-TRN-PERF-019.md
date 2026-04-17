# Requirement: REQ-TRN-PERF-019

## Title

OTDR Characterization of Single-Mode Fiber Runs

## Requirement Statement

All single-mode fiber runs exceeding 10 meters **SHALL** be characterized using Optical Time-Domain Reflectometry (OTDR) with results documenting fiber length, per-event loss, total loss, and reflectance for each connector, splice, and anomaly along the path.

## Rationale

Insertion loss testing (Tier 2) confirms the total end-to-end loss but does not identify where loss occurs along the fiber run. OTDR provides a spatial map of the entire fiber, revealing individual connector losses, splice losses, bends, macrobend points, and manufacturing defects that may be within total budget today but could degrade over time. For single-mode runs — which carry inter-pod, spine-to-spine, and DCI traffic at 400G/800G — OTDR characterization is essential because these links have the tightest optical budgets and the highest impact if they fail. The OTDR trace also serves as a permanent baseline for future troubleshooting.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Test coverage | 100% of single-mode fiber runs exceeding 10 meters |
| OTDR measurements per run | Fiber length, per-event loss (dB), total link loss (dB), and reflectance (dB) at each event |
| Maximum per-connector loss | 0.5 dB per mated connector pair (0.75 dB maximum for field-terminated connectors) |
| Maximum per-splice loss | 0.3 dB per fusion splice |
| Test direction | Bidirectional OTDR traces (tested from both ends) to eliminate dead-zone artifacts |
| Wavelength | Tested at 1310 nm and 1550 nm for single-mode fiber |
| Documentation | Per-run OTDR trace stored as SOR file with link ID, date, technician, and pass/fail status |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** 100% of single-mode runs characterized with bidirectional OTDR at 1310/1550 nm; per-connector loss within 0.5 dB; per-splice loss within 0.3 dB; OTDR traces stored as baseline; all events documented.
2. **Partial Compliance:** OTDR performed on less than 100% of runs (but at least 90%), or tested unidirectionally only, or per-connector loss exceeds 0.5 dB on some connectors without remediation.
3. **Non-Compliance:** OTDR testing is not performed on single-mode runs, or fewer than 90% of runs are tested, or OTDR traces are not retained.

## Dependencies

- REQ-TRN-PERF-018

## References

- TIA-568.3-D — Optical Fiber Cabling and Components Standard
- IEC 61746-1 — Calibration of OTDR
- IEC 61280-4-2 — Installed cable plant attenuation and ORL measurement
- `research/topics/800g-optics-cabling.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
