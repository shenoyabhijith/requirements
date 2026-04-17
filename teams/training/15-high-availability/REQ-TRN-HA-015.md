# Requirement: REQ-TRN-HA-015

## Title

Resilient Power Infrastructure for Network Devices

## Requirement Statement

Training network devices and critical support systems **SHALL** be connected to resilient power infrastructure with redundant (1+1 or N+1) power supplies, diverse A/B power feeds, and minimum 5-minute UPS ride-through at full load.

## Rationale

Network switches, optics, and management systems are the backbone of GPU-to-GPU communication. A power interruption to a spine switch can isolate an entire pod; a power interruption to a leaf switch can disconnect dozens of GPU compute nodes. Resilient power — through redundant power supplies, diverse power feeds, and UPS protection — ensures that network devices survive power transients, single-feed failures, and brief facility-level events without impacting active training jobs.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Power supply redundancy | All spine and leaf switches SHALL have redundant (1+1 or N+1) power supplies |
| Diverse power feeds | Each redundant power supply connected to an independent power feed (A/B feed) |
| UPS protection | Network devices protected by UPS with minimum 5-minute ride-through at full load |
| Power failure tolerance | Loss of any single power supply, single feed, or single PDU SHALL NOT cause device outage |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All spine and leaf switches have redundant power supplies on diverse feeds; UPS provides minimum 5-minute ride-through; loss of any single power supply, feed, or PDU does not cause device outage.
2. **Partial Compliance:** Redundant power supplies are deployed but not on diverse feeds, or UPS ride-through is less than 5 minutes, or some non-critical devices are single-powered.
3. **Non-Compliance:** Network devices are single-powered, or loss of a single power feed causes device outage.

## Dependencies

- REQ-TRN-HA-001

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- `research/topics/power-cooling-network-switches.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
