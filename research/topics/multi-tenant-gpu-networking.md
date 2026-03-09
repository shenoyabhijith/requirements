# Topic Brief: Multi-Tenant GPU Cluster Networking

## Why It Matters

Shared AI infrastructure serving multiple teams, projects, or customers requires
network-level isolation to prevent cross-tenant interference. RoCEv2 lossless
fabrics are particularly challenging for multi-tenancy because PFC supports only
8 traffic classes — far fewer than the number of tenants.

## Core Design Elements

- VXLAN (RFC 7348) provides 16M+ segment IDs (VNIs) for tenant isolation; EVPN
  (RFC 7432 / RFC 8365) distributes MAC/IP bindings via BGP without flood-and-learn
- Pure Type-5 EVPN (IP-VRF only, no MAC learning) is preferred for GPU backends
  due to control-plane simplicity at scale
- Three isolation dimensions: control-plane (Kubernetes RBAC), data-plane (VXLAN
  VNI + ACLs), and resource (GPU/bandwidth quotas)
- GPU partitioning: NVIDIA MIG for up to 7 hardware-isolated instances per GPU;
  SR-IOV for NIC-level virtual function isolation
- PFC limitation: only 8 traffic classes available; one misbehaving tenant sharing
  a PFC priority can cause head-of-line blocking for co-tenants
- ECN/DCQCN is preferred over PFC-only for multi-tenant lossless operation; UEC
  1.0 introduces Credit-Based Flow Control (CBFC) as a PFC alternative
- Per-tenant bandwidth enforcement via DSCP-based QoS with weighted scheduling
  (ETS per IEEE 802.1Qaz) and per-VNI rate limiting
- Tenant GPU + network bandwidth must be co-scheduled (admission control)

## Requirement Angles Students Can Write

- tenant isolation mechanism (VXLAN VNI, VRF, ACLs)
- per-tenant bandwidth guarantees and enforcement method
- GPU partitioning and NIC isolation for shared infrastructure
- inter-tenant encryption (MACsec or IPsec/PSP)
- admission control to prevent network oversubscription
- EVPN overlay model (Type-5 preferred for GPU backends)
- tenant-aware QoS: DSCP mapping, scheduling weights, rate limiting

## Common Mistakes

- treating VXLAN segmentation as equivalent to cryptographic isolation
- sharing a PFC priority across multiple tenants without ECN-based congestion
  control
- allocating GPUs without co-scheduling corresponding network bandwidth
- using time-slicing instead of hardware GPU isolation (MIG) for security-
  sensitive multi-tenancy

## Categories Most Affected

- `10-network-security`
- `07-quality-of-service`
- `06-load-balancing`
- `09-rdma-transport`

## Standards and References

- RFC 7348 (VXLAN)
- RFC 7432 (EVPN)
- RFC 8365 (EVPN as NVO solution)
- IEEE 802.1Qaz (Enhanced Transmission Selection)
- IEEE 802.1Qbb (PFC)
- IEEE 802.1AE (MACsec)
- Ultra Ethernet Consortium 1.0 (CBFC, job-based security)
- OCP ESUN (Ethernet for Scale-Up Networking)
