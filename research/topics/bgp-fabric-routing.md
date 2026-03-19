# Topic Brief: BGP Routing Design for AI Datacenter Fabrics

## Why It Matters

The routing protocol determines convergence speed, path diversity, and control-plane
stability across the entire Clos fabric. RoCEv2 fabrics carrying GPU collective
traffic are extremely sensitive to packet loss; sub-second failover is essential to
avoid training job disruption. At 20,000-GPU scale, even brief convergence events
can stall thousands of GPUs simultaneously — Google data shows a daily link failure
rate of 0.004% in large clusters, translating to potential interruptions almost twice
per hour at massive scale.

## Core Design Elements

- eBGP underlay per RFC 7938: single ASN for super-spines, unique ASN per spine
  group, unique ASN per leaf — prevents path hunting during convergence
- BGP unnumbered (IPv6 link-local peering carrying IPv4 NLRI via RFC 8950)
  eliminates /31 address allocation on every fabric link, dramatically simplifying
  IPAM at scale; however, cross-vendor interoperability remains inconsistent due to
  RFC 8950/RFC 2545 conflicts in link-local next-hop handling — interop testing is
  essential
- EVPN-VXLAN overlay (RFC 7432 / RFC 8365) provides L2/L3 VPN services; pure
  Type-5 (IP-VRF only) is preferred for GPU backends due to control-plane simplicity
- BFD (RFC 5880/5881) detects link/node failures in 100–300 ms with 3x multiplier;
  hardware-offloaded BFD is essential — software BFD on a loaded control-plane CPU
  causes false positives that trigger unnecessary PFC storms and RDMA connection resets
- BGP PIC (Prefix Independent Convergence, draft-ietf-rtgwg-bgp-pic-23) pre-computes
  backup paths for sub-50 ms local failover and sub-500 ms remote failover,
  independent of prefix count; without PIC, convergence can reach 10–200 seconds
- ECMP path count equals spine count — critical for load distribution across the
  fabric; however, standard hash-based ECMP is inadequate for AI traffic patterns
  (low flow-header entropy, elephant flows from collectives cause hash collisions)

## Adaptive Routing and Load Balancing

Standard hash-based ECMP creates hotspots with AI training traffic — Meta documented
up to 30% performance degradation from naive ECMP with path pinning. Three load
balancing granularities exist:

- **Flow-based ECMP (baseline):** all packets of one flow follow one path; simple but
  creates hotspots with elephant flows from collective operations
- **Flowlet-based adaptive routing (current industry sweet spot):** splits flows into
  flowlets (bursts separated by idle gaps) and re-hashes each independently; monitors
  link utilization to redirect flowlets to less-congested paths; flowlet idle timeout
  is a critical tuning parameter (typically microseconds to low milliseconds)
- **Packet spraying (emerging):** every packet sent on a different path; achieves
  near-perfect load balancing but requires hardware reorder buffers at the receiver
  or RDMA Write Only semantics

New IETF work in this space includes FARE (draft-xu-idr-fare-02) for bandwidth-aware
weighted ECMP, and BGP Deterministic Path Forwarding (draft-wang-idr-dpf-00) for
logical fabric partitioning via colored eBGP sessions.

## EVPN vs. Pure L3 Decision Criteria

The overlay choice depends on tenancy model:

- **Single-tenant training backend** — pure L3 BGP ECMP is preferred for simplicity,
  lowest latency overhead, and best convergence behavior
- **Multi-tenant GPU-as-a-Service** — EVPN Type-5 only (IP-VRF, no MAC-VRF) provides
  clean L3 separation without MAC learning overhead; ~50 bytes VXLAN encap overhead
- **L2 adjacency required** — full EVPN with MAC-VRF + IP-VRF (symmetric IRB) is the
  most complex option; avoid unless applications explicitly require L2

## Requirement Angles Students Can Write

- BGP as the underlay routing protocol with per-device or per-tier ASN assignment
- BGP PIC or equivalent prefix-independent convergence with sub-50 ms local and
  sub-500 ms remote failover targets
- BFD timers and hardware-offloaded detection (50 ms intervals, 150 ms detection)
- convergence time targets after single link or single switch failure, independent
  of prefix count
- adaptive load balancing beyond hash-based ECMP (flowlet-level minimum granularity)
- BGP unnumbered interoperability across at least two NOS implementations
- minimum ECMP path diversity (equal to spine count)
- EVPN-VXLAN overlay requirements if multi-tenancy or L2 extension is needed
- route scale capacity per leaf switch
- bandwidth-aware or congestion-aware ECMP weighting
- compatibility with UEC 1.0 congestion signaling specifications

## Common Mistakes

- specifying convergence targets without requiring BFD or PIC
- choosing OSPF/IS-IS for a fabric that exceeds a single area's practical scale
- ignoring the interaction between BFD and Graceful Restart (BFD can tear down
  sessions before GR completes)
- setting BGP hold timers as the failure detection mechanism instead of BFD
- relying on hash-based ECMP without adaptive routing for AI collective traffic
- assuming BGP unnumbered interoperates across vendors without testing
- using software-based BFD on switches with heavy control-plane load (false positives)
- choosing full EVPN when pure L3 would suffice (unnecessary complexity and overhead)

## Categories Most Affected

- `05-routing-protocols`
- `06-load-balancing`
- `15-high-availability`
- `17-ip-addressing`

## Standards and References

- RFC 7938 (BGP for large-scale data centers)
- RFC 7432 (EVPN)
- RFC 8365 (EVPN as NVO solution with VXLAN)
- RFC 8950 (IPv4 NLRI with IPv6 next-hop)
- RFC 5880/5881 (BFD)
- RFC 4271 (BGP-4)
- draft-ietf-rtgwg-bgp-pic-23 (BGP Prefix Independent Convergence, Feb 2026)
- draft-xu-idr-fare-02 (Fully Adaptive Routing Ethernet using BGP, Sep 2024)
- draft-wang-idr-dpf-00 (BGP Deterministic Path Forwarding, Dec 2025)
- draft-sl-rtgwg-far-dcn-25 (Generic Fault-Avoidance Routing for DCN, Feb 2026)
- draft-dong-fantel-state-of-art-00 (State of the Art for Routing in AI Networks)
- Ultra Ethernet Consortium Specification 1.0 (UEC, Jun 2025)
- OCP ESUN v1.0 (Ethernet for Scale-Up Networking)
