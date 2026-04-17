# Requirement: REQ-TRN-RT-009

## Title

EVPN-VXLAN Overlay Restricted to Type-5 IP-VRF

## Requirement Statement

If a network overlay is deployed on the training fabric, it **SHALL** use EVPN with Type-5 IP prefix routes (IP-VRF) only, adding no more than 50 KB of encapsulation overhead per 1000 packets, without MAC-VRF or MAC learning functions.

## Rationale

Training workloads communicate via RoCEv2 over a routed Layer 3 fabric and do not require Layer 2 adjacency between GPU compute nodes. Deploying full EVPN with MAC-VRF introduces MAC learning overhead, increases control-plane state, and adds approximately 50 bytes of VXLAN encapsulation per packet, all of which increase tail latency on latency-sensitive collective operations. Restricting the overlay to Type-5 IP-VRF provides clean Layer 3 tenant separation for multi-tenancy scenarios while preserving the simplicity and performance of the routed underlay.

## Category

- **Domain:** Routing Protocols
- **Priority:** Medium
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Overlay protocol | EVPN-VXLAN per RFC 7432 and RFC 8365 |
| Permitted route types | Type-5 IP prefix routes only |
| Prohibited functions | MAC-VRF, MAC learning, ARP suppression databases for GPU backend traffic |
| Encapsulation overhead | VXLAN encapsulation not applied to intra-VRF traffic that can be routed natively on the underlay |
| Fallback if no overlay needed | Pure Layer 3 BGP ECMP underlay without any overlay is the preferred baseline |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates EVPN Type-5 IP-VRF overlay without MAC-VRF or MAC learning on GPU backend traffic. If multi-tenancy is not required, vendor confirms the fabric operates as a pure Layer 3 routed underlay without overlay.
2. **Partial Compliance:** Vendor deploys EVPN with Type-5 routes but also enables MAC-VRF on some segments, or applies VXLAN encapsulation to intra-VRF traffic that could be routed natively.
3. **Non-Compliance:** Vendor requires full EVPN with MAC-VRF and MAC learning on the GPU backend network, or cannot demonstrate a Type-5-only deployment.

## Dependencies

- REQ-TRN-RT-001

## References

- IETF RFC 7432 (BGP MPLS-Based Ethernet VPN (EVPN))
- IETF RFC 8365 (A Network Virtualization Overlay Solution Using EVPN)
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
