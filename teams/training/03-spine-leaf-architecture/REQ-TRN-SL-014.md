# Requirement: REQ-TRN-SL-014

## Title

Logical and Physical Traffic Separation

## Requirement Statement

The architecture **SHALL** support logical and physical separation of production GPU traffic, storage traffic, management traffic, and out-of-band traffic where required by the system design, using dedicated leaf switches, VRFs, VLANs, or physically independent networks as appropriate.

## Rationale

Mixing production GPU collective traffic with storage, management, or out-of-band traffic on shared infrastructure creates contention that can degrade training performance and complicates security policy enforcement. Separation ensures that management operations, storage checkpointing, and monitoring do not compete with latency-sensitive collective operations, and that a failure or security incident in one traffic domain does not propagate to others.

## Category

- **Domain:** Spine-Leaf Architecture
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Traffic domains | Production GPU, storage, management, out-of-band (minimum 4 domains) |
| Separation mechanism | Dedicated leaf switches, VRFs, VLANs, or physically independent networks |
| Cross-domain traffic | Permitted only through defined firewall or policy enforcement points |
| Out-of-band management | Physically independent network (not shared with production fabric) |
| Security enforcement | ACLs or firewall policies at interconnection points between traffic domains |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor demonstrates logical or physical separation of all four traffic domains, with cross-domain traffic controlled through explicit policy enforcement points, and out-of-band management on a physically independent network.
2. **Partial Compliance:** Vendor separates production GPU and out-of-band traffic but co-mingles storage and management traffic on shared infrastructure with QoS-based isolation and documented justification.
3. **Non-Compliance:** Vendor places all traffic types on a single shared fabric without separation mechanisms, or out-of-band management shares the production data plane.

## Dependencies

- REQ-TRN-SL-001
- REQ-TRN-OOB-001

## References

- RFC 4364 (BGP/MPLS IP Virtual Private Networks (VPNs))
- IEEE 802.1Q (Virtual Bridged Local Area Networks)
- `research/topics/oob-management.md`
- `research/topics/spine-leaf-fabric-design.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
