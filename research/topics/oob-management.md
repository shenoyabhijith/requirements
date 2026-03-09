# Topic Brief: Out-of-Band Management Networks

## Why It Matters

The OOB management network is the lifeline for disaster recovery — it must function
independently when the production data plane is completely down. At 150,000+ node
scale, zero-touch provisioning and event-driven monitoring via OOB are essential for
operational viability.

## Core Design Elements

- BMC (Baseboard Management Controller) on each server provides console access,
  power control, and sensor monitoring independent of the host OS
- DMTF Redfish (RESTful API over HTTPS/JSON) is replacing legacy IPMI for
  scalable, secure management; supports event subscriptions (push model) instead
  of polling
- Physical separation is strongly recommended: dedicated management NICs connected
  to a separate management switch infrastructure with no data-plane connectivity
- OOB network follows its own leaf-spine topology at 1 GbE access speed
- At 150K nodes: ~3,000–4,000 racks, each with a 48-port 1G management ToR,
  aggregating into a 2-tier management fabric
- Console servers (48-port) aggregate serial access for emergency recovery
- DHCP/PXE/TFTP infrastructure on OOB for zero-touch provisioning

## Requirement Angles Students Can Write

- physical or logical separation of management network from data plane
- Redfish API support for BMC lifecycle management (firmware updates, telemetry,
  power control)
- console server density and serial access to all network devices
- OOB network redundancy and availability targets
- zero-touch provisioning capability via OOB (PXE boot, automated config)
- management network bandwidth per node (1 GbE standard)
- security controls for OOB access (VPN/bastion, MFA, no internet exposure)

## Common Mistakes

- using logical separation (VLAN/VRF) instead of physical separation at scale —
  a data-plane failure can take down management access
- relying on IPMI without planning Redfish migration for scalable automation
- polling 150K+ BMCs individually instead of using Redfish event subscriptions
- exposing BMC/IPMI ports to the production network or internet

## Categories Most Affected

- `11-out-of-band-management`
- `16-network-automation`
- `12-monitoring-telemetry`

## Standards and References

- DMTF DSP0266 (Redfish Scalable Platforms Management API)
- DMTF DSP2051 (Redfish Telemetry)
- IPMI v2.0 (legacy BMC protocol)
- RFC 2131 / RFC 8415 (DHCPv4/v6)
- OCP Open System Firmware (OpenBMC)
