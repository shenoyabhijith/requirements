# Requirement: REQ-TRN-PERF-022

## Title

FEC Error Trending During 72-Hour Burn-In Period

## Requirement Statement

Forward Error Correction (FEC) corrected and uncorrected codeword counters **SHALL** be monitored on 100% of fabric links for a minimum of 72 hours after commissioning to identify early-life transceiver or cable failures, with any link exceeding 10 corrected codewords per second sustained for more than 60 seconds flagged for investigation.

## Rationale

Transceivers and cables exhibit "infant mortality" — a disproportionate number of failures occur in the first days of operation due to manufacturing defects, marginal laser performance, or cable stress during installation. FEC masks these defects by correcting bit errors, so the link appears functional even though the underlying signal is degraded. Monitoring FEC correction rates during a 72-hour burn-in period catches these marginal links before they progress to uncorrectable errors and link failures during production operation. The 72-hour window aligns with the sustained stability test (PERF-003) and captures thermal cycling effects as the data center reaches steady-state temperature.

## Category

- **Domain:** Performance Testing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Monitoring coverage | 100% of fabric links (leaf-to-spine, spine-to-spine, inter-pod) |
| Monitoring duration | Minimum 72 hours continuous after commissioning |
| FEC counters monitored | Corrected codewords, uncorrected codewords, symbol errors, and FEC lane distribution |
| Alert threshold | More than 10 corrected codewords per second sustained for 60 seconds triggers investigation |
| Failure threshold | Any uncorrected codeword triggers immediate investigation |
| Sampling interval | FEC counters sampled at 10-second intervals or less |
| Documentation | Per-link FEC trend report with peak correction rate, total corrections, and pass/fail status |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** FEC counters monitored on 100% of links for 72 hours; corrected and uncorrected codewords tracked at 10-second intervals; links exceeding 10 corrections/second for 60 seconds are flagged; any uncorrectable error triggers investigation; per-link trend report generated.
2. **Partial Compliance:** Monitoring covers less than 100% of links (but at least 90%), or duration is less than 72 hours (but at least 24 hours), or sampling interval exceeds 10 seconds.
3. **Non-Compliance:** No FEC trending is performed during burn-in, or FEC counters are not monitored after commissioning.

## Dependencies

- REQ-TRN-PERF-008
- REQ-TRN-PERF-021

## References

- IEEE 802.3df (Physical Layer Specifications for 800 Gbps Ethernet (RS(544,514) FEC))
- OIF-FLEXE-02.1 (FlexE Implementation Agreement (FEC interleaving))
- `research/topics/800g-optics-cabling.md`
- `research/topics/switching-fabric-performance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
