# Requirement: REQ-TRN-IP-007

## Title

Address Space Separation Across Network Domains

## Requirement Statement

The training addressing plan **SHOULD** minimize unnecessary address overlap between training, storage, management, and external network domains.

## Rationale

When training, storage, management, and external domains share overlapping address space, unintended route leaks can direct GPU collective traffic through management paths or expose management interfaces to external networks. Clear address separation between domains enables simple, enforceable security policies at domain boundaries and ensures that failures or misconfigurations in one domain do not propagate reachability into another. At 20,000 to 30,000 GPU scale, even a brief routing leak between domains can disrupt thousands of in-progress training jobs or create security exposure across the fabric.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Training backend address space | Dedicated, non-overlapping block for GPU-to-GPU collective traffic |
| Storage network address space | Dedicated, non-overlapping block for storage-facing interfaces |
| Management address space | Dedicated, non-overlapping block for out-of-band and in-band management |
| External connectivity address space | Dedicated block for interfaces facing external networks |
| Overlap constraint | No subnet overlap between any two domain address blocks |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor address plan assigns dedicated, non-overlapping address blocks to each network domain (training, storage, management, external); no subnet in one domain overlaps with any subnet in another; domain boundaries are documented with the filtering or isolation mechanism used to prevent route leaks.
2. **Partial Compliance:** Vendor separates most domains into non-overlapping blocks but allows overlap between two domains with documented justification, or does not document the isolation mechanism at domain boundaries.
3. **Non-Compliance:** Vendor address plan uses shared or overlapping address space across multiple domains without justification, or no domain separation is documented.

## Dependencies

- REQ-TRN-IP-001
- REQ-TRN-IP-001

## References

- RFC 1918 — Address Allocation for Private Internets
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-01*
*Last Updated: 2026-04-01*
*Status: Draft*
