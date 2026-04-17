# Requirement: REQ-TRN-HA-017

## Title

Facility Fault Cascade Prevention

## Requirement Statement

Facility design **SHOULD** prevent cooling, power, or rack-level faults from cascading into broad training fabric outages, with cooling and power domains aligned to network failure domain boundaries and rack-level faults contained to the affected rack only.

## Rationale

A cooling failure in one row, a power event in one zone, or a rack-level fault can cascade through the network if failure domains are not properly isolated. For example, a cooling failure that causes thermal shutdown of switches in one pod could overload surviving paths with rerouted traffic, triggering congestion and PFC pauses that spread to adjacent pods. Proper facility design — including thermal isolation between zones, independent power domains per pod, and rack-level containment — prevents localized facility events from becoming fabric-wide outages.

## Category

- **Domain:** High Availability
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Cooling isolation | Cooling zones aligned to failure domain boundaries; loss of cooling in one zone SHALL NOT cause thermal shutdown in adjacent zones |
| Power domain isolation | Power distribution aligned to failure domain boundaries; a power event in one zone SHALL NOT propagate to adjacent zones |
| Rack-level containment | A rack-level fault (power, cooling, or physical) SHALL affect only the devices in that rack and its directly connected links |
| Cascade analysis | Documented analysis of facility fault cascade scenarios with identified mitigations |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a facility design with cooling and power domains aligned to network failure domain boundaries; a documented cascade analysis identifies potential facility-to-network fault propagation paths with mitigations; rack-level faults are contained to the affected rack.
2. **Partial Compliance:** Facility design isolates some fault domains but cooling or power zones do not fully align with network failure domains, or cascade analysis is incomplete.
3. **Non-Compliance:** No facility fault cascade analysis is performed, or cooling or power failures in one zone can cascade into adjacent network failure domains.

## Dependencies

- REQ-TRN-HA-005
- REQ-TRN-HA-015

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
