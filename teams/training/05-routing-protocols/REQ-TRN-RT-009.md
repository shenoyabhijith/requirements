# Requirement: REQ-TRN-RT-009
## Title
Multicast Routing for Collective Communication Optimization
## Requirement Statement
The training fabric **SHALL** support PIM-SSM (Protocol Independent Multicast — Source-Specific Multicast) for any multicast-based collective communication optimization, with multicast group join latency not exceeding 100 ms and multicast forwarding state capacity of at least 100,000 (S,G) entries per node.
## Rationale
Certain AI collective communication libraries such as NCCL can leverage network-layer multicast for one-to-many parameter broadcast operations, reducing the total traffic volume for AllBroadcast and ReduceScatter patterns compared to unicast replication. PIM-SSM is preferred over PIM-SM at this scale because it eliminates the shared tree and rendezvous point (RP) architecture, removing a central point of failure and simplifying multicast state management across thousands of nodes. Without sufficient (S,G) state capacity, multicast group joins begin failing silently, causing the communication library to fall back to unicast and increasing fabric traffic volume.
## Category
- **Domain:** Routing Protocols
- **Priority:** Medium
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Multicast routing protocol | PIM-SSM (RFC 4607) — PIM-SM with RP not permitted in training domain |
| Multicast group join latency | ≤ 100 ms from IGMP/MLD join to traffic forwarding |
| Minimum (S,G) state capacity per node | ≥ 100,000 (S,G) entries in hardware |
| IGMP/MLD version | IGMPv3 and MLDv2 mandatory |
| Multicast traffic isolation | Training multicast groups must not leak into management or external domains |
## Compliance Criteria
1. **Full Compliance:** PIM-SSM deployed with ≤ 100 ms group join latency, ≥ 100,000 (S,G) hardware entries per node, IGMPv3/MLDv2 support, and multicast domain isolation verified.
2. **Partial Compliance:** PIM-SSM deployed but (S,G) capacity below 100,000 per node, group join latency between 100 ms and 500 ms, or PIM-SM with RP used in fallback.
3. **Non-Compliance:** No multicast routing support, PIM-SM with RP required as primary, or multicast forwarding state overflows to software.
## Dependencies
- REQ-TRN-RT-001 (Interior Routing Protocol Selection for Training Fabric)
- REQ-TRN-RT-003 (ECMP Load Balancing Across Training Fabric)
## References
- IETF RFC 4607 (Source-Specific Multicast for IP)
- IETF RFC 7761 (Protocol Independent Multicast — Sparse Mode)
- IETF RFC 3376 (Internet Group Management Protocol Version 3)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*

---
