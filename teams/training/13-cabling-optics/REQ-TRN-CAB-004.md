# Requirement: REQ-TRN-CAB-004

## Title

Cabling Capacity for Production, Redundancy, Maintenance, and Expansion

## Requirement Statement

The cabling infrastructure **SHALL** provide sufficient fiber and copper capacity to simultaneously support full production traffic, redundant path requirements, ongoing maintenance activities, and planned expansion, with a minimum of 30% spare fiber count on all backbone runs at initial deployment.

## Rationale

A cabling plant sized only for current production needs cannot absorb the simultaneous demands of redundant path provisioning, maintenance-window re-patching, and incremental growth. Insufficient spare capacity forces operators to choose between maintaining redundancy and adding capacity, increasing the risk of training job failures due to single points of failure or delayed expansions.

## Category

- **Domain:** Cabling and Optics
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Minimum spare fiber count on backbone runs | 30% above production and redundancy needs |
| Minimum spare copper port capacity at patch panels | 20% above production requirements |
| Concurrent maintenance capacity | At least 1 backbone segment serviceable without reducing production below N+1 redundancy |
| Expansion fiber pre-provisioning | Dark fibers installed for 30,000-GPU buildout |
| Spare patch panel positions | Minimum 25% spare patch panel positions at each patching field |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor's design includes at least 30% spare backbone fiber, 20% spare copper capacity, supports concurrent maintenance without loss of N+1 redundancy, and pre-provisions dark fibers for the 30,000-GPU expansion target.
2. **Partial Compliance:** Vendor provides spare backbone fiber but at less than 30%, or does not pre-provision dark fibers for the full expansion target.
3. **Non-Compliance:** Vendor's cabling capacity covers only current production needs with no documented spare capacity for redundancy, maintenance, or expansion.

## Dependencies

- REQ-TRN-CAB-001
- REQ-TRN-CAB-009

## References

- TIA-568 Structured Cabling Standard
- TIA-758 Customer-Owned Outside Plant Telecommunications Infrastructure

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-16*
*Last Updated: 2026-04-16*
*Status: Draft*
