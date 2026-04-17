# Requirement: REQ-TRN-PERF-016

## Title

Production-Representative Test Environment

## Requirement Statement

Performance testing **SHALL** be conducted using representative hardware, optics, cabling, and software versions intended for production deployment.

## Rationale

Test results obtained on different hardware revisions, optic types, cable lengths, or software versions than what will be deployed in production cannot be reliably extrapolated. Differences in ASIC forwarding behavior, optic error rates, cable signal integrity, and software forwarding paths can produce materially different throughput, latency, and error characteristics. At 20,000-GPU scale, a performance shortfall discovered after deployment because testing was done on non-representative equipment results in costly remediation and delayed production readiness.

## Category

- **Domain:** Performance Testing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Hardware match | Switch platform, ASIC revision, and NIC model identical to production bill of materials |
| Optics match | Transceiver model, vendor, and firmware revision identical to production specification |
| Cabling match | Cable type (DAC, AOC, or SMF/MMF), length range, and connector type representative of production deployment |
| Software match | Network operating system version, firmware version, and configuration templates identical to production-intended versions |
| Deviation documentation | Any deviation from production-representative equipment requires written justification and risk assessment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All test equipment matches the production bill of materials for hardware, optics, cabling, and software versions; any deviations are documented with written justification and risk assessment.
2. **Partial Compliance:** Test equipment matches production specification for most components but one or more elements (e.g., optics vendor, cable length, software version) differ without documented justification.
3. **Non-Compliance:** Performance testing is conducted on equipment that does not represent the production deployment, or deviations are not documented.

## Dependencies

- REQ-TRN-PERF-011

## References

- IETF RFC 2544 — Benchmarking Methodology for Network Interconnect Devices
- `research/topics/800g-optics-cabling.md`
- `research/topics/performance-testing-acceptance.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
