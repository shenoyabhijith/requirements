# Topic Brief: BGP Routing Design for AI Datacenter Fabrics

## Why It Matters

The routing protocol determines convergence speed, path diversity, and control-plane
stability across the entire Clos fabric. RoCEv2 fabrics carrying GPU collective
traffic are extremely sensitive to packet loss; sub-second failover is essential to
avoid training job disruption.

## Core Design Elements

- eBGP underlay per RFC 7938: single ASN for super-spines, unique ASN per spine
  group, unique ASN per leaf — prevents path hunting during convergence
- BGP unnumbered (IPv6 link-local peering carrying IPv4 NLRI) eliminates /31
  address allocation on every fabric link, dramatically simplifying IPAM at scale
- EVPN-VXLAN overlay (RFC 7432 / RFC 8365) provides L2/L3 VPN services; pure
  Type-5 (IP-VRF only) is preferred for GPU backends due to control-plane simplicity
- BFD (RFC 5880/5881) detects link/node failures in 100–300 ms with 3x multiplier
- BGP PIC (Prefix Independent Convergence) pre-computes backup paths for sub-50 ms
  failover independent of prefix count
- ECMP path count equals spine count — critical for load distribution across the
  fabric

## Requirement Angles Students Can Write

- BGP as the underlay routing protocol with per-device or per-tier ASN assignment
- BFD timers and detection thresholds for fast failure detection
- convergence time targets after single link or single switch failure
- minimum ECMP path diversity (equal to spine count)
- EVPN-VXLAN overlay requirements if multi-tenancy or L2 extension is needed
- route scale capacity per leaf switch

## Common Mistakes

- specifying convergence targets without requiring BFD or PIC
- choosing OSPF/IS-IS for a fabric that exceeds a single area's practical scale
- ignoring the interaction between BFD and Graceful Restart (BFD can tear down
  sessions before GR completes)
- setting BGP hold timers as the failure detection mechanism instead of BFD

## Categories Most Affected

- `05-routing-protocols`
- `06-load-balancing`
- `15-high-availability`
- `17-ip-addressing`

## Standards and References

- RFC 7938 (BGP for large-scale data centers)
- RFC 7432 (EVPN)
- RFC 8365 (EVPN as NVO solution with VXLAN)
- RFC 5880/5881 (BFD)
- RFC 4271 (BGP-4)
- draft-ietf-rtgwg-bgp-pic (BGP Prefix Independent Convergence)
