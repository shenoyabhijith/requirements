# Requirement: REQ-TRN-QOS-001

## Title

Backend Traffic Classification and DSCP Assignment

## Requirement Statement

The network infrastructure **SHALL** classify all backend fabric traffic into a minimum of four distinct traffic classes — RDMA collective operations (reference DSCP 26, AF31), Congestion Notification Packets (CNP, reference DSCP 48, CS6), storage I/O (reference DSCP 16, CS2), and management/frontend (reference DSCP 0, CS0 best-effort) — and assign each class a dedicated hardware queue that is consistently applied across all Top-of-rack (ToR), leaf, and spine switches in the backend network.

## Rationale

Distributed training workloads simultaneously generate RDMA all-reduce collective traffic, checkpoint storage I/O, congestion signaling (CNP), and control-plane traffic, all competing for shared fabric bandwidth. Without explicit per-class DSCP mapping enforced uniformly across every switch, a single misclassified port causes traffic to share queues with incompatible scheduling behavior, introducing latency spikes that stall collective operations and reduce GPU utilization. Consistent classification is also the prerequisite for all downstream QoS policies including PFC scope, bandwidth reservations, and congestion management.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum number of traffic classes | 4 (RDMA collective, CNP, storage I/O, management/frontend) |
| DSCP assignment | Each traffic class assigned a unique, documented DSCP value |
| Queue assignment | Each DSCP value mapped to a dedicated hardware queue |
| Scope of enforcement | 100% of ToR, leaf, and spine switches in the backend network |
| DSCP trust boundary | DSCP markings set by compute node NICs; the network trusts and preserves these markings end-to-end |

## Compliance Criteria

1. **Full Compliance:** Vendor documents all four (or more) traffic classes with assigned DSCP values and hardware queue mappings, and demonstrates via configuration audit or lab test that the mapping is uniformly applied across all ToR, leaf, and spine switches in the backend fabric with no reclassification or remarking at any intermediate hop.
2. **Partial Compliance:** Vendor supports the required traffic classes and DSCP values but applies the mapping inconsistently (e.g., only on leaf switches, or with different queue assignments at the spine tier), or documents fewer than four distinct traffic classes.
3. **Non-Compliance:** Vendor does not support per-class DSCP-to-queue mapping, applies a single best-effort class to all backend traffic, or cannot demonstrate consistent classification across all switch tiers.

## Dependencies

- None

## References

- IEEE 802.1Q (VLAN tagging and Class of Service / PCP marking)
- IEEE 802.1Qaz (Enhanced Transmission Selection — weighted queue scheduling)
- IETF RFC 2474 (Definition of the Differentiated Services Field in IPv4 and IPv6 Headers)
- IETF RFC 2597 (Assured Forwarding PHB Group — AF DSCP codepoints)
- IETF RFC 3246 (Expedited Forwarding PHB — EF for strict-priority treatment)
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
