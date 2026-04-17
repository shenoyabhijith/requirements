# Requirement: REQ-TRN-SL-017

## Title

Maintenance, Replacement, and Technology Refresh with Controlled Impact

## Requirement Statement

The fabric **SHALL** support maintenance, replacement, and technology refresh of switches, optics, and cabling with controlled impact to live operations, ensuring that no single maintenance event reduces aggregate fabric bandwidth by more than 1/N (where N is the number of spine switches) and that affected traffic reconverges within 1 second, with no more than 5% throughput reduction and traffic drained within 30 seconds before maintenance begins.

## Rationale

At 20,000-GPU scale, the network must support ongoing hardware lifecycle activities including switch software upgrades, optic replacements, and eventual technology refresh to higher-speed interfaces. If maintenance events cause widespread disruption, training jobs must checkpoint and pause, wasting GPU compute time. Controlled-impact maintenance procedures ensure that operational activities can proceed during production hours when necessary, without unacceptable risk to running workloads.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum bandwidth reduction per maintenance event | 1/N of aggregate fabric bandwidth |
| Traffic reconvergence time | Shall not exceed 1 second |
| Graceful maintenance support | Switches must support graceful shutdown and traffic drain procedures |
| Hot-swap optics | Optic modules must be replaceable without switch reboot |
| Concurrent maintenance limit | One spine switch or one leaf switch at a time within a pod |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates graceful switch shutdown and traffic drain procedures that limit bandwidth reduction to 1/N, reconverge within 1 second, and support hot-swap optic replacement without switch reboot.
2. **Partial Compliance:** Vendor supports graceful maintenance but reconvergence exceeds 1 second (up to 3 seconds), or optic replacement requires a brief port-level reset.
3. **Non-Compliance:** Vendor does not support graceful shutdown or traffic drain, or maintenance events cause uncontrolled traffic loss exceeding 1/N of fabric bandwidth.

## Dependencies

- REQ-TRN-SL-008
- REQ-TRN-SL-007

## References

- RFC 8326 — Graceful BGP Session Shutdown
- RFC 7938 — Use of BGP for Routing in Large-Scale Data Centers
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
