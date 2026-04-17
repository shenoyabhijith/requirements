# Requirement: REQ-INF-PWR-003

## Title

Power Delivery Prioritizing Service Continuity, Fault Isolation, and Maintainability

## Requirement Statement

The power delivery architecture **SHALL** provide a minimum of 2N redundancy for all power paths serving inferencing GPU compute nodes and frontend network equipment, with automatic transfer between redundant paths completing within 10 milliseconds, and **SHALL** support concurrent maintenance of any single power path without reducing available capacity below the active inferencing service load.

## Rationale

Inferencing services are user-facing and latency-sensitive, requiring continuous power delivery without perceptible interruption. Redundant power paths with fast automatic transfer ensure that single-point electrical failures do not cause service disruption. Concurrent maintainability allows planned maintenance without scheduling service downtime, which is critical for 24x7 inferencing availability.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Redundancy level | Minimum 2N for all power paths to GPU compute nodes and frontend network equipment |
| Automatic transfer time | 10 milliseconds or less |
| Concurrent maintenance | Any single power path maintainable without reducing capacity below active service load |
| Transfer switch testing | Automatic transfer **SHALL** be testable without service interruption |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates 2N power path redundancy with automatic transfer within 10 ms, concurrent maintenance capability, and non-disruptive transfer switch testing.
2. **Partial Compliance:** Vendor provides 2N redundancy but transfer time exceeds 10 ms, or concurrent maintenance requires partial load reduction.
3. **Non-Compliance:** Vendor provides less than 2N redundancy, automatic transfer exceeds 20 ms, or maintenance requires service interruption.

## Dependencies

- REQ-INF-PWR-004

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers (Tier III/IV)
- NFPA 70 — National Electrical Code
- IEEE 3006.7 — Recommended Practice for Determining the Reliability of 7x24 Continuous Power Systems
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
