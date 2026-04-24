# Requirement: REQ-INF-RT-004
## Title
BGP Underlay and Overlay Routing Architecture for Inference
## Requirement Statement
The inference cluster **SHALL** deploy eBGP as the underlay routing protocol between all spine and leaf nodes in a BGP-only or BGP-over-IS-IS architecture, with BGP EVPN as the overlay control plane for any tenant or VXLAN segmentation layer, and no iBGP route reflectors permitted within the inference fabric core.
## Rationale
eBGP between every leaf-spine pair eliminates the route reflector hierarchy, which introduces single points of failure and convergence bottlenecks. In an inference environment where every millisecond of routing instability is user-visible, eliminating shared control plane components reduces the blast radius of any single routing node failure. BGP EVPN provides a standardized overlay for multi-model and multi-tenant inference deployments without flood-and-learn mechanisms that generate excessive control plane load when thousands of inference worker endpoints register simultaneously during scale-out events.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Inferencing
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Underlay routing protocol | eBGP (RFC 7938 BGP for large-scale data centers) |
| Overlay control plane | BGP EVPN (RFC 7432) over VXLAN (RFC 7348) |
| Route reflector prohibition | No iBGP route reflectors within inference fabric core |
| BGP session type | eBGP between all directly connected leaf-spine pairs |
| Maximum BGP prefix count | ≥ 300,000 prefixes supported in fabric RIB |
## Compliance Criteria
1. **Full Compliance:** eBGP underlay deployed between all leaf-spine pairs with BGP EVPN overlay, no iBGP route reflectors in fabric core, and ≥ 300,000 prefix RIB capacity validated.
2. **Partial Compliance:** eBGP underlay present but iBGP route reflectors used for overlay, or prefix capacity below 300,000 but above 100,000.
3. **Non-Compliance:** iBGP full mesh or route reflector used as primary underlay, or BGP EVPN not supported as overlay control plane.
## Dependencies
- REQ-INF-RT-001 (Interior Routing Protocol Selection for Inference Fabric)
- REQ-INF-RT-003 (ECMP Load Balancing Across Inference Fabric)
## References
- IETF RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)
- IETF RFC 7432 (BGP MPLS-Based Ethernet VPN)
- IETF RFC 7348 (Virtual eXtensible Local Area Network)

---
*Author: Qasim Cheema*
*Team: Inferencing*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
