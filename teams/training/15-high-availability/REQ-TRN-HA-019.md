# Requirement: REQ-TRN-HA-019

## Title

Software Version Consistency Across Fabric

## Requirement Statement

All network devices of the same role (leaf, spine, super-spine) **SHALL** run the same validated network operating system version, with no more than 2 approved NOS versions active in the production fabric at any time during rolling upgrades.

## Rationale

Software version inconsistency across the fabric creates unpredictable behavior — different versions may implement different default ECN thresholds, different ECMP hash algorithms, or different BFD timer ranges. When troubleshooting an issue, operators must first determine which software version each device runs before they can assess whether the behavior is expected. Limiting the fabric to a single validated version (with a temporary second version during rolling upgrades) ensures consistent behavior, simplifies troubleshooting, and prevents version-specific bugs from affecting only some paths.

## Category

- **Domain:** High Availability
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Version consistency | All devices of the same role running the same validated NOS version |
| Maximum concurrent versions | 2 (current and upgrade target) during rolling upgrade windows only |
| Validation requirement | Each NOS version validated in non-production environment before fabric-wide deployment |
| Version tracking | Centralized inventory of NOS version per device, auditable at any time |
| Upgrade completion window | Rolling upgrade across all devices of a role completed within 7 days |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All devices of each role run the same validated NOS version; no more than 2 versions active during upgrades; each version validated pre-deployment; centralized version inventory maintained; rolling upgrades complete within 7 days.
2. **Partial Compliance:** Most devices are consistent but some run a third version, or upgrade completion exceeds 7 days, or version inventory is not centralized.
3. **Non-Compliance:** More than 2 NOS versions active outside upgrade windows, or versions are not tracked, or untested versions are deployed to production.

## Dependencies

- REQ-TRN-HA-018

## References

- `research/topics/high-availability-convergence.md`
- `research/topics/network-automation-intent.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
