# Requirement: REQ-INF-SEC-009

## Title

ACL and TCAM Scale for Tenant Policy Enforcement

## Requirement Statement

The network infrastructure **SHALL** support a minimum of 16,000 ACL entries per switch in hardware TCAM, covering both IPv4 and IPv6 access control lists, to enforce tenant-level security policies at line rate without software fallback.

## Rationale

Multi-tenant inferencing clusters require per-tenant ingress and egress ACLs on leaf and spine switches to enforce isolation and security policies. With 64 or more tenants per switch, each requiring ingress and egress rules across multiple interfaces, TCAM capacity directly limits the granularity of enforceable security policies. Insufficient TCAM causes policy overflow to software processing, introducing variable latency that degrades inference response times and violates tail-latency SLAs.

## Category

- **Domain:** Network Security
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| ACL entries per switch | Minimum of 16,000 in hardware TCAM |
| IPv4 ACE consumption | 1 TCAM entry per IPv4 ACE |
| IPv6 ACE consumption | 2 TCAM entries per IPv6 ACE |
| Enforcement speed | Line rate — no software fallback for ACL processing |
| Coverage | All leaf and spine switches in the inferencing fabric |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates at least 16,000 hardware TCAM entries available for ACLs per switch, with line-rate enforcement of both IPv4 and IPv6 ACLs and no software fallback. TCAM allocation is documented.
2. **Partial Compliance:** Vendor provides 16,000+ TCAM entries but IPv6 ACLs require software processing, or TCAM capacity is only available in a non-default switch profile that limits other features.
3. **Non-Compliance:** Vendor hardware supports fewer than 16,000 ACL entries in TCAM, or ACL enforcement relies on software processing that introduces variable latency.

## Dependencies

- REQ-INF-SEC-005

## References

- `research/topics/network-security-zero-trust.md`
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
