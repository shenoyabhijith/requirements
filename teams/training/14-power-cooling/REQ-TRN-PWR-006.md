# Requirement: REQ-TRN-PWR-006

## Title

Fault Domain Segmentation Aligned with Compute, Storage, and Network Boundaries

## Requirement Statement

Critical power and cooling systems **SHALL** be segmented into independent fault domains that align with the compute, storage, and network fault-domain boundaries, such that a failure within one power or cooling fault domain affects no more than one compute fault domain and the corresponding fraction of total cluster capacity.

## Rationale

Large-scale AI training jobs span thousands of GPUs across multiple racks and rows. If power or cooling fault domains do not align with compute and network boundaries, a single infrastructure failure can disrupt workloads across multiple unrelated fault domains, amplifying blast radius and extending recovery time. Aligned segmentation limits the impact of any single infrastructure failure to a predictable fraction of the cluster.

## Category

- **Domain:** Power and Cooling
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum compute fault domains affected per power fault | 1 |
| Maximum compute fault domains affected per cooling fault | 1 |
| Fault domain capacity fraction | No single fault domain exceeds 12.5% of total cluster capacity |
| Minimum number of independent power fault domains | 8 |
| Minimum number of independent cooling fault domains | 8 |
| Maximum GPU impact per fault domain | No single fault domain failure affects more than 5% of total GPU population |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides fault-domain maps showing that power and cooling domains are aligned with compute/network domains, no single fault domain exceeds 12.5% of total capacity, and a failure in one power or cooling domain affects at most one compute fault domain.
2. **Partial Compliance:** Vendor provides fault-domain segmentation but alignment is incomplete, or a single domain exceeds 12.5% of cluster capacity.
3. **Non-Compliance:** Power and cooling systems are not segmented into fault domains, or a single failure can affect multiple compute fault domains simultaneously.

## Dependencies

- REQ-TRN-PWR-007
- REQ-TRN-PWR-020

## References

- TIA-942-B, Telecommunications Infrastructure Standard for Data Centers
- IEEE Std 3006.5, Recommended Practice for Analyzing Reliability Data
- NFPA 70, National Electrical Code, Article 700 (Emergency Systems)

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
