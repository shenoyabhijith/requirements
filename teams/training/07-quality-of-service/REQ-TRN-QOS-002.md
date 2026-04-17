# Requirement: REQ-TRN-QOS-002

## Title

Traffic Identification and Policy Documentation

## Requirement Statement

RDMA, collective communication, storage access, orchestration, management, telemetry, and backup traffic **SHALL** be identified and treated according to a documented QoS policy that specifies the DSCP marking, queue assignment, scheduling weight, and loss/latency tolerance for each traffic type.

## Rationale

A QoS design is only as effective as its documentation. Without a single authoritative policy document mapping each traffic type to its marking, queue, scheduling behavior, and performance expectations, individual device configurations drift over time, new device deployments are configured inconsistently, and troubleshooting becomes guesswork. The documented policy serves as the contract between the network design and the operations team, enabling consistent enforcement and auditable compliance across all 20,000+ ports in the fabric.

## Category

- **Domain:** Quality of Service
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Traffic types documented | RDMA/collective, CNP, storage, orchestration, management, telemetry, backup — minimum 7 classes |
| Policy fields per class | DSCP value, 802.1p priority, queue assignment, scheduling discipline (SP/DWRR), scheduling weight, PFC enabled/disabled, ECN enabled/disabled, loss tolerance, latency tolerance |
| Policy format | Structured document or table, version-controlled |
| Coverage | Policy applies to 100% of hosts, leaf switches, spine switches, and gateway devices |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a documented QoS policy covering all 7+ traffic types with DSCP, queue, scheduling, PFC, ECN, and tolerance specifications per class; the policy is version-controlled and applies to 100% of devices.
2. **Partial Compliance:** Policy is documented but covers fewer than 7 traffic types, or some fields (e.g., loss tolerance, ECN state) are missing.
3. **Non-Compliance:** No documented QoS policy exists, or traffic types are not explicitly identified with their treatment.

## Dependencies

- REQ-TRN-QOS-001

## References

- IETF RFC 2474 — Definition of the Differentiated Services Field (DS Field)
- IEEE 802.1Qaz — Enhanced Transmission Selection
- `research/topics/qos-traffic-classification.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
