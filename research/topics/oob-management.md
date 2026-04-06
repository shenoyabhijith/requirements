# Topic Brief: Out-of-Band Management Networks

## Why It Matters

The OOB management network is the lifeline for disaster recovery — it must function
independently when the production data plane is completely down. At 20,000 node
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
- At 20K nodes: ~400–530 racks, each with a 48-port 1G management ToR,
  aggregating into a 2-tier management fabric
- Console servers (48-port) aggregate serial access for emergency recovery
- DHCP/PXE/TFTP infrastructure on OOB for zero-touch provisioning

## Key Technical Thresholds (Verified 2025-2026)

### Redfish API
- Current version: DMTF DSP0266 v1.23.1 (December 2025)
- Two eventing models: Push-style (HTTP POST webhooks) and Server-Sent Events
  (SSE via GET on ServerSentEventUri)
- SSE is preferred at scale — eliminates per-BMC polling overhead
- DSP2051 (Redfish Telemetry): MetricReports pushed via HTTPS POST or SSE,
  supports interval-triggered and threshold-triggered collection
- Replaces IPMI v2.0 for all routine operations

### Console Servers
- Standard high-density: 48 ports per 1U
- Best-in-class: 96 ports per 1U (available from multiple vendors)
- Serial speed: 115200 baud standard
- At 20K nodes with ~500 racks: approximately 210-250 console servers needed
  at 96-port density

### Management Network Bandwidth
- 1 GbE per BMC port remains the standard (confirmed by NVIDIA DGX SuperPOD
  reference architectures)
- 10 GbE reserved for management aggregation/spine uplinks, not per-node BMC
- Emerging: PON-based OOB replacing Ethernet aggregation at hyperscale

### Zero-Touch Provisioning
- Legacy PXE: TFTP-based, no encryption, BIOS-era
- UEFI HTTP Boot (UEFI 2.5+): eliminates TFTP dependency, supports HTTPS
- iPXE: open-source, adds HTTPS, scripting, menus, Digest auth
- Best practice: iPXE chainloaded via DHCP with HTTPS boot for secure ZTP

### BMC Firmware Updates at Scale
- Per-node BMC update: typically 10-15 minutes (reboot cycle)
- Redfish SimpleUpdate enables parallel batched updates
- Practical parallelism: 50-200 concurrent updates (limited by management
  network bandwidth and BMC HTTP server capacity)
- 20K nodes at 100 parallel: ~33 hours; at 200 parallel: ~17 hours
- Staggered rolling updates recommended for training clusters to avoid
  disrupting active training jobs

### Management Network Availability
- Target: 99.99% (52.6 min/year downtime)
- Requires redundant OOB leaf-spine, dual-homed management switches
- 99.999% (5.26 min/year) is aspirational and typically reserved for
  production fabric SLAs, not management networks

### DHCP/DNS Scale
- ISC Kea DHCP: multi-threaded (default from v2.4.0+), handles 20K+ leases
- Optimal at up to 16 cores; backend: MySQL or PostgreSQL for lease persistence
- Redundant Kea pair in hot-standby HA mode
- DNS: PowerDNS or BIND9 with ~25K records (BMC + switches + services) is trivial

### OpenBMC
- OCP recommends OpenBMC (Linux Foundation project)
- OCP DC-SCM 2.1 spec standardizes BMC module hardware
- Hyperscalers (Meta, Microsoft) use OpenBMC
- For RFP: require Redfish conformance; SHOULD support OpenBMC or OCP-compliant
  firmware

### Console Access Methods
- IPMI SOL: legacy, unencrypted, limited to UART speed (~115200 baud)
- SSH-based console (OpenBMC/Redfish): encrypted, faster, scriptable
- Best practice: require SSH-based serial console; SOL as fallback for
  pre-OS/BIOS recovery only

### Management VRF Isolation
- RFC 8040 (RESTCONF) for programmatic config of management plane
- Management VRF: dedicated routing instance isolating OOB from data plane
- Physical separation preferred over logical (VLAN/VRF) at 20K-node scale
- RFC 4364 defines VRF architecture

## Requirement Angles Students Can Write

- physical or logical separation of management network from data plane
- Redfish API support for BMC lifecycle management (firmware updates, telemetry,
  power control)
- console server density and serial access to all network devices
- OOB network redundancy and availability targets
- zero-touch provisioning capability via OOB (PXE boot, automated config)
- management network bandwidth per node (1 GbE standard)
- security controls for OOB access (VPN/bastion, MFA, no internet exposure)
- DHCP/DNS infrastructure scale for management endpoints
- parallel BMC firmware update capability
- management network monitoring and alerting
- emergency recovery via OOB network

## Common Mistakes

- using logical separation (VLAN/VRF) instead of physical separation at scale —
  a data-plane failure can take down management access
- relying on IPMI without planning Redfish migration for scalable automation
- polling 20K BMCs individually instead of using Redfish event subscriptions
- exposing BMC/IPMI ports to the production network or internet
- not accounting for concurrent firmware update bandwidth when sizing management
  network uplinks
- sequential BMC firmware updates at scale (140+ days for 20K nodes)

## Categories Most Affected

- `11-out-of-band-management`
- `16-network-automation`
- `12-monitoring-telemetry`
- `10-network-security` — OOB access controls

## Standards and References

- DMTF DSP0266 v1.23.1 (Redfish Scalable Platforms Management API)
- DMTF DSP2051 (Redfish Telemetry)
- IPMI v2.0 (legacy BMC protocol)
- RFC 2131 / RFC 8415 (DHCPv4/v6)
- RFC 8040 (RESTCONF)
- RFC 4364 (VRF architecture)
- UEFI Specification 2.5+ (HTTP Boot)
- OCP Open System Firmware (OpenBMC)
- OCP DC-SCM 2.1 (BMC module hardware standard)
- NIST SP 800-63B (Authentication and Lifecycle Management)
- NIST SP 800-53 Rev. 5 — IA-2 (Identification and Authentication)
