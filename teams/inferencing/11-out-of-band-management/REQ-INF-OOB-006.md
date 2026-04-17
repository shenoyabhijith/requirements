# Requirement: REQ-INF-OOB-006

## Title

Management Network Bandwidth per Node

## Requirement Statement

The out-of-band management network **SHALL** provide a minimum of 1 GbE dedicated bandwidth per BMC port on each GPU compute node, with 10 GbE uplinks from each management top-of-rack switch to the management spine tier.

## Rationale

Inferencing clusters require sufficient management bandwidth for concurrent BMC telemetry streaming, firmware updates, console access, and provisioning operations. At 20,000 nodes, aggregated management traffic during fleet-wide operations (e.g., firmware updates or telemetry bursts) can saturate underprovisioned management links, delaying incident response and extending service recovery time. 1 GbE per BMC with 10 GbE spine uplinks provides adequate headroom for concurrent management operations.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| BMC port bandwidth | 1 GbE per GPU compute node |
| Management ToR uplink | 10 GbE to management spine tier |
| Management ToR port count | Minimum of 48 ports per management ToR switch |
| Oversubscription ratio | Maximum 4.8:1 at the management ToR uplink tier |
| Coverage | 100% of GPU compute nodes connected to management fabric |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides 1 GbE per BMC port on all GPU compute nodes, 10 GbE uplinks from management ToR switches to the management spine, and 48-port or higher management ToR switches with an oversubscription ratio of 4.8:1 or better.
2. **Partial Compliance:** Vendor provides 1 GbE per BMC but management ToR uplinks are less than 10 GbE, or oversubscription ratio exceeds 4.8:1.
3. **Non-Compliance:** Vendor provides less than 1 GbE per BMC port, or management bandwidth is shared with production data-plane traffic.

## Dependencies

- REQ-INF-OOB-001

## References

- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
