# Requirement: REQ-TRN-HA-016

## Title

Single Power Component Failure Tolerance

## Requirement Statement

The infrastructure **SHALL** tolerate single-cord, single-feed, or single-PDU failures where dual-power designs are specified, with each surviving feed/cord/PSU having sufficient capacity to sustain the device at 100% load and no impact to network device availability.

## Rationale

Dual-power designs exist to protect against the most common electrical failure modes — a cord becoming disconnected, a feed tripping, or a PDU failing. If a dual-power design does not actually survive these events — due to incorrect wiring, misconfigured load balancing, or insufficient capacity on the surviving feed — the redundancy is ineffective. This requirement mandates that dual-power designs be validated for actual single-component failure tolerance, not just provisioned on paper.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Cord failure tolerance | Device continues operating on surviving power supply after any single cord disconnection |
| Feed failure tolerance | Device continues operating after loss of either A or B power feed |
| PDU failure tolerance | Device continues operating after failure of any single PDU serving it |
| Capacity verification | Each surviving feed/cord/PSU SHALL have sufficient capacity to sustain the device at full load without oversubscription |
| Validation method | Single-cord and single-feed failure tests performed during commissioning |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that every dual-powered network device continues operating at full load after single-cord, single-feed, and single-PDU failures; surviving power path has sufficient capacity; failure tests are performed during commissioning.
2. **Partial Compliance:** Dual-power design is implemented but not validated through failure testing, or surviving path capacity is marginal (above 90% utilization at full device load).
3. **Non-Compliance:** Dual-power design is specified but a single-cord, feed, or PDU failure causes device outage, or failure testing is not performed.

## Dependencies

- REQ-TRN-HA-015

## References

- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- `research/topics/power-cooling-network-switches.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
