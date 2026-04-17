# Requirement: REQ-INF-IP-004

## Title

Dynamic Address Allocation for Auto-Scaled Inference Instances

## Requirement Statement

The IP addressing architecture **SHALL** support dynamic address allocation for auto-scaled inference instances, with new instances receiving a routable address and becoming reachable within 30 seconds of a scale-out event.

## Rationale

Inference workloads scale dynamically — orchestrators add GPU compute instances when request volume increases and remove them when demand drops. Each new instance needs a routable IP address, correct DSCP classification, and load balancer registration before it can serve traffic. If address allocation is manual or slow, auto-scaling is bottlenecked by network provisioning, defeating the purpose of elastic inference capacity. Dynamic allocation via IPAM integration ensures that scaling events are not gated by IP address availability.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Allocation time | New instance receives routable address within 30 seconds of scale-out request |
| Deallocation time | Address returned to pool within 60 seconds of instance termination |
| IPAM integration | Address allocation via API (DHCP, REST, or orchestrator-native) — no manual assignment |
| Address pool capacity | Pool sized for 2x the maximum planned concurrent inference instances |
| Conflict prevention | IPAM prevents duplicate address assignment across concurrent scale events |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** New instances receive addresses within 30 seconds; deallocation within 60 seconds; allocation is API-driven; pool is sized for 2x max instances; no duplicate addresses.
2. **Partial Compliance:** Allocation occurs but exceeds 30 seconds (up to 60 seconds), or pool sizing is less than 2x, or some allocations are manual.
3. **Non-Compliance:** Address allocation is manual, or allocation time exceeds 60 seconds, or duplicate addresses are possible.

## Dependencies

- REQ-INF-IP-003
- REQ-TRN-IP-004

## References

- RFC 2131 — Dynamic Host Configuration Protocol (DHCP)
- `research/topics/ip-addressing-scale.md`
- `research/topics/network-automation-intent.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
