# Requirement: REQ-INF-SEC-005

## Title

Multi-Tenant Data-Plane Isolation

## Requirement Statement

The network infrastructure **SHALL** enforce data-plane isolation between tenants using per-tenant VRF instances and VXLAN VNIs with ingress ACLs, ensuring zero cross-tenant traffic leakage under all operating conditions including link and switch failures.

## Rationale

Inferencing clusters serve multiple tenants on shared infrastructure, where each tenant's model-serving traffic must remain isolated from other tenants. Without enforced data-plane isolation, a misconfigured or compromised tenant can intercept or inject traffic into another tenant's inference pipeline, compromising model confidentiality and data integrity. VRF and VXLAN VNI separation with ACL enforcement provides cryptographically verifiable tenant boundaries that maintain isolation even during failure scenarios.

## Category

- **Domain:** Network Security
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Isolation mechanism | Per-tenant VRF instance + dedicated VXLAN VNI |
| ACL enforcement | Ingress ACLs preventing cross-tenant traffic at leaf switches |
| Cross-tenant leakage | Zero packets crossing tenant boundaries under normal and failure conditions |
| Tenant scale | Support for at least 64 concurrent tenants |
| Failure behavior | Isolation maintained during single link or switch failures |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates per-tenant VRF and VXLAN VNI isolation with ingress ACLs, achieving zero cross-tenant leakage under normal operation and during simulated link or switch failures. At least 64 concurrent tenants are supported.
2. **Partial Compliance:** Vendor provides VXLAN VNI separation but without per-tenant VRF or ingress ACLs, or cross-tenant isolation is not verified during failure scenarios, or tenant scale is below 64.
3. **Non-Compliance:** Vendor relies on VLAN-only separation without VRF or VXLAN, or cannot demonstrate zero cross-tenant traffic leakage.

## Dependencies

- REQ-INF-SEC-002

## References

- RFC 7348 — Virtual eXtensible Local Area Network (VXLAN)
- RFC 4364 — BGP/MPLS IP Virtual Private Networks (VPNs)
- `research/topics/multi-tenant-gpu-networking.md`
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
