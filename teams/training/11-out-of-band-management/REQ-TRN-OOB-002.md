# Requirement: REQ-TRN-OOB-002

## Title

Redfish API for BMC Lifecycle Management

## Requirement Statement

The out-of-band management infrastructure **SHALL** support the DMTF Redfish API (DSP0266 version 1.20 or later) on all GPU compute node BMCs for firmware updates, power control, sensor telemetry, and event-driven alerting via Server-Sent Events (SSE), with no reliance on legacy IPMI polling for routine management operations.

## Rationale

Training clusters at 20,000-node scale generate continuous BMC telemetry and require coordinated firmware lifecycle management. IPMI v2.0 polling does not scale — individually polling 20,000 BMCs creates excessive management network traffic and delays fault detection. Redfish SSE event subscriptions enable push-based alerting that detects hardware faults within seconds, reducing the risk that a failing node silently degrades a long-running training job's collective operations.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| API standard | DMTF Redfish DSP0266 version 1.20 or later |
| Eventing model | Server-Sent Events (SSE) for push-based alerting — no IPMI polling for routine operations |
| Required capabilities | Firmware update (SimpleUpdate), power control, sensor telemetry, event subscriptions |
| Transport security | HTTPS with TLS 1.2 or later |
| Node coverage | 100% of GPU compute node BMCs |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates Redfish DSP0266 v1.20+ on all GPU compute node BMCs, with SSE event subscriptions replacing IPMI polling for routine telemetry. SimpleUpdate, power control, and sensor telemetry all functional over HTTPS.
2. **Partial Compliance:** Vendor supports Redfish but at a version earlier than 1.20, or requires IPMI polling for some routine operations, or SSE eventing is not available on all BMCs.
3. **Non-Compliance:** Vendor relies solely on IPMI v2.0 for BMC management, or BMCs do not expose a RESTful management interface.

## Dependencies

- REQ-TRN-OOB-001

## References

- DMTF DSP0266 — Redfish Scalable Platforms Management API
- DMTF DSP2051 — Redfish Telemetry
- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
