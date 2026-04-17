# Requirement: REQ-TRN-SEC-005

## Title

Researcher and Job Isolation Boundaries

## Requirement Statement

The network infrastructure **SHALL** enforce network isolation between research groups and training jobs using per-group VRF instances and per-job VXLAN VNIs, preventing any implicit inter-job or inter-group trust on the backend and frontend training networks.

## Rationale

Training clusters run concurrent jobs for different research groups, each processing proprietary datasets and model architectures. Without network-level job isolation, gradient and checkpoint traffic from one job is accessible to nodes participating in other jobs, risking data leakage and intellectual property exposure. Per-group VRF and per-job VNI boundaries ensure that training jobs operate in cryptographically distinct network domains, protecting job integrity and enabling secure multi-tenancy on shared training infrastructure.

## Category

- **Domain:** Network Security
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Group isolation | Per-research-group VRF instance |
| Job isolation | Per-training-job VXLAN VNI within each group VRF |
| Inter-job trust | Zero — no implicit trust between jobs, even within the same research group |
| Policy lifecycle | Isolation policies created at job scheduling and removed at job completion |
| Failure behavior | Isolation maintained during single link or switch failures |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates per-group VRF and per-job VNI isolation with zero inter-job traffic leakage. Isolation policies are dynamically provisioned at job scheduling and removed at job completion. Isolation is maintained during simulated failures.
2. **Partial Compliance:** Vendor provides group-level VRF isolation but not per-job VNI separation, or isolation policies require manual provisioning rather than automated lifecycle management.
3. **Non-Compliance:** Vendor cannot enforce network-level separation between concurrent training jobs, or relies on host-level-only isolation without network enforcement.

## Dependencies

- REQ-TRN-SEC-002

## References

- RFC 7348 (Virtual eXtensible Local Area Network (VXLAN))
- RFC 4364 (BGP/MPLS IP Virtual Private Networks (VPNs))
- `research/topics/multi-tenant-gpu-networking.md`
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
