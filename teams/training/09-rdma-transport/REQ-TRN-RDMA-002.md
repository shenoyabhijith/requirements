# Requirement: REQ-TRN-RDMA-002

## Title

RDMA End-Host Configuration Verification

## Requirement Statement

RDMA validation **SHALL** include end-host configuration verification for NIC settings, MTU, QoS mappings, congestion control parameters, and firmware compatibility on 100% of GPU compute nodes before RDMA performance testing begins.

## Rationale

RDMA performance is highly sensitive to end-host configuration. A single GPU compute node with an incorrect MTU, mismatched DSCP-to-priority mapping, outdated firmware, or disabled hardware offload can silently degrade its own performance and, through PFC pause propagation, impact neighboring nodes and rails. At 20,000-GPU scale, manual verification is impractical and error-prone. Automated end-host verification ensures that every node enters RDMA testing with a known-good configuration, preventing false failures caused by misconfiguration rather than fabric deficiency.

## Category

- **Domain:** RDMA Transport
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| NIC settings verified | Link speed, hardware offload state (checksum, TSO, LRO), RSS queue count, and interrupt coalescing |
| MTU verification | Configured MTU matches design value (9,000 bytes or as specified) on 100% of RDMA-capable interfaces |
| QoS mapping verification | DSCP-to-priority and priority-to-queue mappings match design on 100% of GPU compute nodes |
| Congestion control verification | DCQCN or equivalent congestion control algorithm enabled with parameters matching design specification |
| Firmware compatibility | NIC firmware version confirmed against a documented compatibility matrix for the switch OS and RDMA transport |
| Coverage | 100% of GPU compute nodes verified; no sampling |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor verifies NIC settings, MTU, QoS mappings, congestion control parameters, and firmware compatibility on 100% of GPU compute nodes before RDMA performance testing; verification results are documented per-node with pass/fail status; any non-conforming node is remediated before testing proceeds.
2. **Partial Compliance:** Vendor performs end-host verification but on a statistical sample rather than 100% of nodes, or one or more configuration categories (NIC settings, MTU, QoS, congestion control, firmware) are not verified.
3. **Non-Compliance:** Vendor does not perform end-host configuration verification before RDMA performance testing, or RDMA testing proceeds with known configuration inconsistencies.

## Dependencies

- REQ-TRN-RDMA-001

## References

- InfiniBand Trade Association — RoCEv2 Specification
- IEEE 802.1Qbb — Priority-based Flow Control
- `research/topics/lossless-ethernet.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
