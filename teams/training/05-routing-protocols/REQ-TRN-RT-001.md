# Requirement: REQ-TRN-RT-001

## Title

Layer 3 Routed BGP Underlay with Per-Device ASN Assignment

## Requirement Statement

The training network fabric **SHALL** use a Layer 3 routed underlay based on eBGP with a unique autonomous system number (ASN) assigned to each leaf switch and each spine tier, supporting a minimum of 30000 GPU compute nodes with a 1:1 oversubscription ratio at the spine tier, in accordance with RFC 7938.

## Rationale

Distributed training jobs rely on lossless collective operations (all-reduce, all-gather) that are extremely sensitive to path changes and convergence events. A Layer 3 routed eBGP underlay with per-device ASN assignment eliminates spanning-tree failure domains, provides deterministic convergence behavior, and prevents path hunting during topology changes. Without a routed underlay at this scale, Layer 2 failure domains can cause broadcast storms or prolonged reconvergence that stalls tens of thousands of GPUs simultaneously and increases job completion time.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Underlay routing protocol | eBGP per RFC 7938 |
| ASN assignment model | Unique ASN per leaf switch; unique ASN per spine tier |
| Fabric scale supported | Minimum of 30,000 GPU compute nodes across the routed underlay |
| Layer 2 domain boundary | Layer 2 domains SHALL NOT extend beyond a single rack |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates an eBGP-based Layer 3 routed underlay with unique ASN assignment per leaf switch and per spine tier, supporting the required fabric scale, with Layer 2 domains confined to a single rack.
2. **Partial Compliance:** Vendor provides a Layer 3 routed underlay using BGP but uses a shared ASN across multiple leaf switches, or permits Layer 2 domains to span more than one rack.
3. **Non-Compliance:** Vendor proposes a Layer 2 fabric, uses a non-BGP underlay routing protocol, or cannot demonstrate per-device ASN assignment at the required scale.

## Dependencies

- None

## References

- IETF RFC 7938 (Use of BGP in Large-Scale Data Centers)
- IETF RFC 4271 (A Border Gateway Protocol 4 (BGP-4))
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
