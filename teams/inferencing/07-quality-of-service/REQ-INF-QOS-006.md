# Requirement: REQ-INF-QOS-006

## Title

Fabric-Wide QoS Policy Uniformity and Configuration Drift Detection

## Requirement Statement

The network infrastructure **SHALL** enforce an identical DSCP-to-queue traffic classification policy and per-class scheduling configuration across 100% of Top-of-rack (ToR), leaf, and spine switches in the backend inference fabric, with any deviation from the baseline policy detectable by the network management system within 60 seconds of occurrence.

## Rationale

In a multi-tier Clos fabric serving 20,000 NVIDIA GPUs, a single switch with a mismatched DSCP-to-queue mapping silently reclassifies RDMA inference flows into a lossy best-effort queue — producing TTFT spikes and retransmissions that appear only on GPU compute nodes whose traffic traverses that switch, making root cause analysis difficult and time-consuming. Consistent enforcement across every fabric tier ensures that QoS guarantees established at the ToR are preserved end-to-end through leaf and spine switches and are not overridden by configuration drift introduced during maintenance, software upgrades, or automated provisioning events. Without automated drift detection, a misconfigured switch may degrade inference serving quality for hours or days before being identified through user-visible latency complaints.

## Category

- **Domain:** Quality of Service
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Policy scope | DSCP-to-queue classification map and per-class scheduling weights (SP + DWRR) |
| Switch coverage | 100% of ToR, leaf, and spine switches in the backend inference fabric |
| Drift detection latency | ≤ 60 seconds from the time a configuration deviation occurs to the time the network management system raises an alert |
| Baseline definition | Machine-readable QoS policy template stored in the network management system, used as the authoritative reference for compliance checks |
| Audit method | Automated continuous or periodic configuration comparison between running switch state and the baseline template; manual polling is not sufficient |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates, via lab test, that when a DSCP-to-queue mapping or scheduling weight on any ToR, leaf, or spine switch is modified to differ from the baseline policy, the network management system generates an alert within 60 seconds. Vendor also demonstrates that 100% of fabric switches report their active QoS configuration to the management system at intervals consistent with the detection latency requirement.
2. **Partial Compliance:** Vendor provides automated drift detection but covers only a subset of switch tiers (e.g., leaf and spine but not ToR), or the detection latency exceeds 60 seconds under normal operating conditions. Alternatively, vendor provides a manually-triggered audit tool but no continuous monitoring.
3. **Non-Compliance:** Vendor provides no automated mechanism to detect QoS configuration drift; policy consistency can only be verified by manually inspecting individual switch configurations.

## Dependencies

- REQ-INF-QOS-005

## References

- IEEE 802.1Qaz (Enhanced Transmission Selection — scheduling configuration subject to uniformity requirement)
- IEEE 802.1Qbb (Priority-based Flow Control — PFC priority assignment subject to uniformity requirement)
- IETF RFC 2474 (Differentiated Services Field — DSCP codepoints)
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-18*
*Last Updated: 2026-04-18*
*Status: Draft*
