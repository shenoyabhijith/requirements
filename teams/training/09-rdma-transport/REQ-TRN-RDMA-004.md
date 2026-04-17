# Requirement: REQ-TRN-RDMA-004

## Title

PFC Pause Propagation and Head-of-Line Blocking Validation

## Requirement Statement

PFC behavior **SHALL** be validated to ensure that pause propagation does not create head-of-line blocking beyond the intended traffic class or beyond one switch hop from the congestion source.

## Rationale

Priority Flow Control prevents packet loss by pausing the upstream sender when a queue fills, but poorly tuned PFC thresholds or insufficient headroom can cause pause frames to propagate multiple hops upstream, creating head-of-line blocking that stalls traffic across an entire rail or pod — including flows that are not contributing to the congestion. This "PFC storm" behavior is one of the most damaging failure modes in lossless Ethernet fabrics and can reduce GPU utilization to near zero across thousands of nodes. Validating that PFC pauses remain contained is essential to confirming that the lossless fabric operates safely under load.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| PFC containment | Pause propagation SHALL NOT extend beyond one switch hop from the congestion source under test conditions |
| Traffic class isolation | PFC pauses on one traffic class SHALL NOT affect forwarding on other traffic classes on the same port |
| Test scenario | Induced congestion on a single egress port with at least 4:1 incast ratio while monitoring PFC counters on adjacent and upstream switches |
| PFC counter monitoring | PFC pause frame transmit and receive counters recorded on all switches within two hops of the congestion point |
| Headroom validation | Switch buffer headroom sufficient to absorb in-flight data during PFC pause without dropping packets, verified at maximum cable length |
| PFC storm detection | PFC watchdog or equivalent mechanism confirmed operational and capable of disabling a stuck port within 100 milliseconds |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates that PFC pause propagation does not extend beyond one hop from the congestion source; traffic class isolation is maintained (pauses on one class do not affect others); PFC counters are recorded on all switches within two hops; buffer headroom is validated at maximum cable length; PFC watchdog disables stuck ports within 100 milliseconds.
2. **Partial Compliance:** Vendor validates PFC behavior but pause propagation extends beyond one hop under some conditions, or traffic class isolation is not fully verified, or PFC watchdog response exceeds 100 milliseconds.
3. **Non-Compliance:** Vendor does not validate PFC pause propagation behavior, or PFC storms are observed during testing without detection or mitigation.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-TRN-RDMA-003

## References

- IEEE 802.1Qbb — Priority-based Flow Control
- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
