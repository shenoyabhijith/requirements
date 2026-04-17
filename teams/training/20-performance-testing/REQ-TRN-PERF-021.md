# Requirement: REQ-TRN-PERF-021

## Title

Transceiver DOM Baseline Capture at Commissioning

## Requirement Statement

Digital Optical Monitoring (DOM) readings **SHALL** be captured and recorded on 100% of installed transceivers at commissioning to establish a per-transceiver performance baseline, including Tx power, Rx power, temperature, supply voltage, and laser bias current.

## Rationale

Transceivers degrade over time — laser output decreases, bias current increases to compensate, and temperature sensitivity changes. Without a commissioning baseline, operators cannot determine whether a transceiver's current DOM readings represent normal operation or degradation. A baseline captured at installation provides the reference point for trend analysis, predictive maintenance, and troubleshooting. When a link begins showing elevated FEC errors months later, comparing current DOM values to the commissioning baseline immediately reveals whether the transceiver is degrading or whether the problem is elsewhere in the link.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Capture coverage | 100% of installed transceivers (leaf, spine, super-spine, gateway) |
| DOM parameters captured | Tx optical power (dBm), Rx optical power (dBm), temperature (°C), supply voltage (V), laser bias current (mA) |
| Capture timing | Within 24 hours of transceiver installation and link-up |
| Baseline storage | Per-transceiver baseline stored with transceiver serial number, port ID, date, and link partner |
| Threshold comparison | Captured values compared against transceiver manufacturer's datasheet specifications; out-of-spec transceivers flagged for replacement |
| Retention | Baseline records retained for the operational life of the transceiver |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** DOM baseline captured on 100% of transceivers within 24 hours of installation; all 5 parameters recorded with serial number and port ID; out-of-spec transceivers identified; baselines retained for transceiver lifetime.
2. **Partial Compliance:** Baseline captured on less than 100% (but at least 90%), or fewer than 5 DOM parameters recorded, or capture occurs more than 24 hours after installation.
3. **Non-Compliance:** No DOM baseline is captured at commissioning, or baselines are not retained.

## Dependencies

- REQ-TRN-PERF-018
- REQ-TRN-PERF-008

## References

- SFF-8472 (Diagnostic Monitoring Interface for Optical Transceivers)
- SFF-8636 (Management Interface for 4-lane Modules and Cables)
- CMIS 5.0 (Common Management Interface Specification (for OSFP/QSFP-DD800))
- `research/topics/800g-optics-cabling.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
