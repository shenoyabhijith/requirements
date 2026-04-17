# Requirement: REQ-INF-RT-003

## Title

Anycast Gateway for Inference Service Endpoints

## Requirement Statement

The fabric **SHALL** support distributed anycast gateways so that inference service endpoints receive a consistent default gateway IP and MAC address on every leaf switch, enabling workload mobility and active-active load distribution without gateway failover delays.

## Rationale

Inference workloads are frequently scheduled, migrated, or scaled across racks by orchestration platforms. If the default gateway is tied to a specific leaf switch, migrating an inference container or VM requires either re-learning the gateway or waiting for a failover, both of which cause request drops and latency spikes. A distributed anycast gateway ensures the same gateway IP and MAC are present on every leaf, so inference endpoints maintain uninterrupted connectivity regardless of which rack they are placed in. This directly protects time to first token and service availability during scaling events.

## Category

- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Anycast gateway scope | Consistent gateway IP and MAC on every leaf switch within a tenant VLAN/VNI |
| Failover behavior | Zero gateway failover delay during workload migration between racks |
| Protocol support | EVPN-VXLAN with symmetric IRB or equivalent distributed gateway mechanism |
| Scale | Supported across all tenant VRFs and VNIs simultaneously |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates the same gateway IP and MAC address active on every leaf within a tenant segment; inference endpoints migrated between racks maintain connectivity without re-learning the gateway; anycast gateway operates across all tenant VRFs simultaneously.
2. **Partial Compliance:** Vendor supports anycast gateway but only on a subset of leaves or VRFs, or a brief traffic disruption occurs during workload migration.
3. **Non-Compliance:** Vendor uses a primary/backup gateway model requiring failover, or the gateway IP/MAC differs across leaf switches.

## Dependencies

- REQ-INF-RT-002

## References

- RFC 7432 — BGP MPLS-Based Ethernet VPN
- RFC 8365 — A Network Virtualization Overlay Solution Using EVPN
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-02*
*Last Updated: 2026-04-02*
*Status: Draft*
