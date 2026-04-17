# Requirement: REQ-TRN-RDMA-008

## Title

Lossless Priority Class Assignment for RDMA Traffic

## Requirement Statement

A dedicated lossless traffic class **SHALL** be assigned for RDMA traffic using Priority-based Flow Control (IEEE 802.1Qbb), with PFC enabled on exactly 1 priority class for RDMA and disabled on all other priority classes across 100% of RDMA-carrying ports.

## Rationale

Enabling PFC globally across all traffic classes causes head-of-line blocking where non-RDMA traffic (management, monitoring, storage) can trigger pause frames that stall RDMA flows. By restricting PFC to a single dedicated priority class carrying RoCEv2 traffic, the fabric limits pause propagation to RDMA flows only and allows other traffic classes to absorb drops without disrupting GPU collective operations. This scoped configuration is a fundamental best practice for lossless Ethernet fabrics at scale and prevents PFC storm propagation from non-critical traffic.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| PFC-enabled priority classes | Exactly one dedicated priority class for RDMA traffic (e.g., Priority 3 or Priority 4) |
| PFC scope | PFC **SHALL NOT** be enabled on non-RDMA traffic classes |
| DSCP-to-priority mapping | RoCEv2 data packets mapped to the PFC-enabled priority class (e.g., DSCP 24 to Priority 3) |
| CNP priority | Congestion Notification Packets (CNPs) **SHALL** be assigned a separate strict-priority class (e.g., DSCP 48 to Priority 7) |
| End-to-end consistency | PFC priority assignment **SHALL** be consistent across all NICs, leaf switches, and spine switches in the backend fabric |
| Port coverage | PFC configuration applied to 100% of ports carrying RDMA traffic |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates PFC enabled on exactly one priority class dedicated to RDMA traffic; PFC is disabled on all other priority classes; DSCP-to-priority mappings for RoCEv2 and CNP traffic are consistent across all NICs and switches; CNP traffic is in a separate strict-priority queue; configuration is verified on 100% of RDMA-carrying ports.
2. **Partial Compliance:** Vendor enables PFC on the RDMA traffic class but also enables PFC on one or more additional non-RDMA priority classes, or DSCP-to-priority mappings are inconsistent across some devices.
3. **Non-Compliance:** Vendor enables PFC globally on all priority classes, or does not configure a dedicated lossless priority class for RDMA traffic.

## Dependencies

- REQ-TRN-RDMA-001
- REQ-TRN-RDMA-007

## References

- IEEE 802.1Qbb (Priority-based Flow Control)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- IETF RFC 3168 (Explicit Congestion Notification)
- `research/topics/lossless-ethernet.md`
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
