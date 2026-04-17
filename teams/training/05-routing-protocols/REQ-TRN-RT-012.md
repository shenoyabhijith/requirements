# Requirement: REQ-TRN-RT-012

## Title

BGP Maximum Prefix Limits per Session

## Requirement Statement

Each BGP session **SHALL** enforce a maximum prefix limit that triggers a session teardown and operator alert when the number of received prefixes exceeds 150% of the expected prefix count for that peer type.

## Rationale

At 20,000 to 30,000 GPU scale, a software bug or misconfiguration on a single switch can cause it to advertise thousands of spurious routes, propagating across the fabric and consuming routing table memory on every downstream peer. Without maximum prefix limits, this failure mode can destabilize the entire control plane, causing widespread convergence events that stall collective operations across all active training jobs. A prefix limit acts as a circuit breaker — isolating the faulty session before the blast radius expands fabric-wide.

## Category

- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum prefix threshold | 150% of expected prefix count per peer type |
| Action on threshold breach | Session teardown and operator alert |
| Warning threshold | Alert at 80% of maximum prefix limit without session teardown |
| Session recovery | Manual reset or configurable automatic restart with minimum 30-minute hold-down timer |
| Coverage | 100% of eBGP sessions across the fabric |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor configures maximum prefix limits on 100% of eBGP sessions; sessions tear down and generate an alert when received prefixes exceed 150% of the expected count; a warning alert fires at 80% of the limit; session recovery requires manual intervention or observes a minimum 30-minute hold-down before automatic restart.
2. **Partial Compliance:** Vendor supports maximum prefix limits but does not apply them to all sessions, or the warning threshold is not configurable, or automatic restart occurs without a hold-down timer.
3. **Non-Compliance:** Vendor does not support or does not configure maximum prefix limits on BGP sessions.

## Dependencies

- REQ-TRN-RT-001
- REQ-TRN-RT-006

## References

- RFC 4271 — A Border Gateway Protocol 4 (BGP-4)
- RFC 7454 — BGP Operations and Security
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-02*
*Last Updated: 2026-04-02*
*Status: Draft*
