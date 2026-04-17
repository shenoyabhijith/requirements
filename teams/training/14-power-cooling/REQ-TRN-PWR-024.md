# Requirement: REQ-TRN-PWR-024

## Title

Avoidance of Localized Power Bottlenecks Limiting Density or Expansion

## Requirement Statement

The electrical distribution architecture **SHALL** provide uniform power density availability across all rack positions, such that no individual rack, row, or pod is constrained to less than 95% of the design power density due to upstream electrical bottlenecks including feeder capacity, transformer ratings, or switchgear limitations.

## Rationale

Localized power bottlenecks create stranded rack capacity and prevent uniform deployment of high-density GPU compute nodes. Training clusters require consistent power density across all positions to maintain balanced job scheduling and avoid leaving GPUs idle due to power constraints in specific physical locations. Uneven power availability complicates capacity planning and delays cluster expansion.

## Category

- **Domain:** Power and Cooling
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum per-rack power availability | 95% of design power density at every rack position |
| Feeder utilization limit | No single feeder **SHALL** exceed 80% continuous utilization under steady-state training load |
| Transformer loading uniformity | Load imbalance across transformers **SHALL NOT** exceed 10% |
| Expansion readiness | Spare feeder capacity **SHALL** be pre-provisioned for a minimum of 50% additional rack positions |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates uniform power density across all rack positions with no position below 95% of design, feeder utilization under 80%, transformer balance within 10%, and spare feeder capacity for 50% expansion.
2. **Partial Compliance:** Vendor meets rack-level density targets but cannot demonstrate feeder headroom or transformer balance within specified limits.
3. **Non-Compliance:** Vendor design results in rack positions constrained below 95% of design power density, or lacks spare feeder capacity for expansion.

## Dependencies

- REQ-TRN-PWR-021
- REQ-TRN-PWR-032

## References

- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- NFPA 70 (National Electrical Code)
- IEEE 141 (Recommended Practice for Electric Power Distribution for Industrial Plants)
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
