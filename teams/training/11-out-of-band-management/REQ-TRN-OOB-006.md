# Requirement: REQ-TRN-OOB-006

## Title

Management Network Bandwidth and Topology

## Requirement Statement

The out-of-band management network **SHALL** provide a minimum of 1 GbE dedicated bandwidth per BMC port on each GPU compute node, with 10 GbE uplinks from each management top-of-rack switch to a dedicated management leaf-spine fabric.

## Rationale

Training clusters at 20,000-node scale generate significant management traffic during operations such as fleet-wide firmware updates, BMC telemetry collection, and bulk provisioning. Insufficient management bandwidth causes telemetry gaps and firmware update failures that can leave nodes in inconsistent states, risking training job disruptions. A dedicated management leaf-spine fabric with 1 GbE per BMC and 10 GbE spine uplinks ensures that management operations complete reliably without contending for data-plane bandwidth.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| BMC port bandwidth | 1 GbE per GPU compute node |
| Management ToR uplink | 10 GbE to management spine tier |
| Management fabric topology | Dedicated leaf-spine, separate from training fabric |
| Management ToR port count | Minimum of 48 ports per management ToR switch |
| Oversubscription ratio | Maximum 4.8:1 at the management ToR uplink tier |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor provides 1 GbE per BMC on all GPU compute nodes, 10 GbE uplinks from management ToR switches to a dedicated management spine, and 48-port or higher management ToR switches with oversubscription of 4.8:1 or better.
2. **Partial Compliance:** Vendor provides 1 GbE per BMC but management uplinks are less than 10 GbE, or management fabric shares spine switches with the training fabric.
3. **Non-Compliance:** Vendor provides less than 1 GbE per BMC, or management traffic shares the training data-plane network without a dedicated management fabric.

## Dependencies

- REQ-TRN-OOB-001

## References

- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
