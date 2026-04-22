# Requirement: REQ-TRN-RP-004
## Title
BGP Underlay and Overlay Routing Architecture
## Requirement Statement
The training cluster **SHALL** deploy eBGP as the underlay routing protocol between all spine and leaf nodes in a BGP-only or BGP-over-IS-IS architecture, with BGP EVPN as the overlay control plane for any tenant or VXLAN segmentation layer, and no iBGP route reflectors permitted within the training fabric core.
## Rationale
BGP unnumbered with eBGP between every leaf-spine pair eliminates the need for a route reflector hierarchy, which introduces single points of failure and convergence bottlenecks at scale. At 20,000-GPU scale, iBGP full-mesh or route reflector designs fail to scale without careful hierarchical design that adds operational complexity. eBGP between directly connected nodes provides simpler failure domain isolation and faster per-prefix convergence. BGP EVPN provides a standardized overlay control plane for multi-tenancy and VXLAN encapsulation without requiring flood-and-learn mechanisms that generate excessive control plane load at this scale.
## Category
- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Underlay routing protocol | eBGP (RFC 7938 BGP for large-scale data centers) |
| Overlay control plane | BGP EVPN (RFC 7432) over VXLAN (RFC 7348) |
| Route reflector prohibition | No iBGP route reflectors within training fabric core |
| BGP session type | eBGP between all directly connected leaf-spine pairs |
| Maximum BGP prefix count | ≥ 500,000 prefixes supported in fabric RIB |
## Compliance Criteria
1. **Full Compliance:** eBGP underlay deployed between all leaf-spine pairs with BGP EVPN overlay, no iBGP route reflectors in fabric core, and ≥ 500,000 prefix RIB capacity validated.
2. **Partial Compliance:** eBGP underlay present but iBGP route reflectors used for overlay, or prefix capacity below 500,000 but above 100,000.
3. **Non-Compliance:** iBGP full mesh or route reflector used as primary underlay, or BGP EVPN not supported as overlay control plane.
## Dependencies
- REQ-TRN-RP-001 (Interior Routing Protocol Selection for Training Fabric)
- REQ-TRN-RP-003 (ECMP Load Balancing Across Training Fabric)
## References
- IETF RFC 7938 (Use of BGP for Routing in Large-Scale Data Centers)
- IETF RFC 7432 (BGP MPLS-Based Ethernet VPN)
- IETF RFC 7348 (Virtual eXtensible Local Area Network)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
