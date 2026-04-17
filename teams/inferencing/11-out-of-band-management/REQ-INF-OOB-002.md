# Requirement: REQ-INF-OOB-002

## Title

Redfish API for BMC Lifecycle Management

## Requirement Statement

The out-of-band management infrastructure **SHALL** support the DMTF Redfish API (DSP0266 version 1.20 or later) on all GPU compute node BMCs for firmware updates, power control, sensor telemetry, and event-driven alerting via Server-Sent Events (SSE).

## Rationale

Inferencing clusters require rapid, automated management actions to maintain serving availability. Legacy IPMI v2.0 does not scale to 20,000 nodes due to its polling model and limited security capabilities. Redfish provides a RESTful, HTTPS-secured API with event-driven subscriptions that enable operators to monitor and manage the entire fleet programmatically, reducing mean time to recovery and supporting always-on inferencing service levels.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| API standard | DMTF Redfish DSP0266 version 1.20 or later |
| Eventing model | Server-Sent Events (SSE) for push-based alerting |
| Required capabilities | Firmware update (SimpleUpdate), power control, sensor telemetry, event subscriptions |
| Transport security | HTTPS with TLS 1.2 or later |
| Node coverage | 100% of GPU compute node BMCs |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates Redfish DSP0266 v1.20+ on all GPU compute node BMCs, with functional SSE event subscriptions, firmware update via SimpleUpdate, power control, and sensor telemetry over HTTPS.
2. **Partial Compliance:** Vendor supports Redfish but at a version earlier than 1.20, or lacks SSE eventing support (polling only), or does not support SimpleUpdate for firmware lifecycle management.
3. **Non-Compliance:** Vendor relies solely on IPMI v2.0 for BMC management without Redfish API support, or BMCs do not expose a RESTful management interface.

## Dependencies

- REQ-INF-OOB-001

## References

- DMTF DSP0266 (Redfish Scalable Platforms Management API)
- DMTF DSP2051 (Redfish Telemetry)
- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
