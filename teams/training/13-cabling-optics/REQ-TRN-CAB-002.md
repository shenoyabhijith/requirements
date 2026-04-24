# Requirement: REQ-TRN-CAB-002

## Title

Cable Plant Expansion Capacity for Training Pods

## Requirement Statement

The training network infrastructure **SHALL** reserve at least 20% spare structured-cabling pathway capacity per pod and support the addition of one new production pod without recabling active links in existing production pods.

## Rationale

Training clusters expand in repeatable blocks, and recabling active links during growth creates avoidable outage and contamination risk in dense high-speed environments. Reserved pathway capacity and non-disruptive expansion support faster scale-out while protecting running jobs and ongoing maintenance operations.

## Category

- **Domain:** Cabling and Optics
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Spare pathway capacity | 20% minimum per pod |
| Expansion target | One additional production pod without recabling existing active links |
| Maintenance constraint | Existing production links remain in service during expansion |
| Scope | Trunks, patch panels, and cable-routing pathways |

## Compliance Criteria

1. **Full Compliance:** Vendor provides a cable-plant design with at least 20% spare pathway capacity per pod and demonstrates that one additional pod can be added without disrupting active production links.
2. **Partial Compliance:** Vendor reserves spare capacity below 20% but above 10%, or expansion requires limited maintenance windows without permanent recabling of active links.
3. **Non-Compliance:** Vendor provides no reserved pathway capacity, or pod expansion requires disruptive recabling of active production links.

## Dependencies

- None

## References

- TIA-568
- EN 50600
- `research/topics/800g-optics-cabling.md`

---

*Author: Karthik*  
*Team: Training*  
*Date Created: 2026-04-24*  
*Last Updated: 2026-04-24*  
*Status: Draft*
