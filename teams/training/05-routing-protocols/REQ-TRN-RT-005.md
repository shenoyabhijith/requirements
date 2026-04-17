# Requirement: REQ-TRN-RT-005

## Title

Routing Architecture Horizontal Scalability

## Requirement Statement

The training fabric routing architecture **SHALL** support scaling from an initial deployment to a minimum of 60000 GPU compute nodes achieving 100% growth headroom by adding leaf switches, spine switches, or pods without modifying the ASN assignment scheme, routing policy, or BGP peering model of existing devices.

## Rationale

AI training workloads grow rapidly as models increase in parameter count and organizations expand GPU capacity. A routing architecture that requires redesign to scale forces disruptive migration of running training jobs and introduces risk of extended outages. Requiring 2x headroom beyond the initial 30,000-GPU deployment ensures the fabric can grow incrementally without architectural dead-ends that increase cost and delay capacity expansion.

## Category

- **Domain:** Routing Protocols
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Initial deployment scale | 30,000 GPU compute nodes |
| Minimum scalable target | 60,000 GPU compute nodes |
| Growth mechanism | Addition of leaf switches, spine switches, pods, or spine tiers |
| Existing device impact | Zero configuration changes to ASN assignment, routing policy, or BGP peering model on existing devices |
| ASN space | Sufficient unique ASNs to support the scalable target without reassignment |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates a routing design that scales from 30,000 to 60,000 GPU compute nodes by adding switches or pods, with no changes to ASN assignment, routing policy, or BGP peering configuration on existing devices. ASN space accommodates the full target.
2. **Partial Compliance:** Vendor scales to 60,000 GPU compute nodes but requires minor configuration changes on existing devices such as adding new BGP peer statements, without modifying ASN assignments or routing policy.
3. **Non-Compliance:** Vendor cannot scale beyond the initial deployment without redesigning the ASN scheme, changing routing policy on existing devices, or replacing existing switches.

## Dependencies

- REQ-TRN-RT-001

## References

- IETF RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/bgp-fabric-routing.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
