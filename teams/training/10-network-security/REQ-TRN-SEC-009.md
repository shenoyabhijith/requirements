# Requirement: REQ-TRN-SEC-009

## Title

ACL Capacity for Job-Level Policy Enforcement

## Requirement Statement

The network infrastructure **SHALL** support a minimum of 16,000 ACL entries per switch in hardware TCAM, covering both IPv4 and IPv6, with the ability to dynamically provision and remove per-job ACLs within 5 seconds of job scheduling or completion.

## Rationale

Training clusters dynamically schedule and de-schedule jobs that each require network-level isolation enforced via ACLs. With multiple concurrent training jobs sharing the same fabric, TCAM must accommodate per-job rules across all active jobs simultaneously. Dynamic ACL provisioning ensures that isolation policies take effect immediately when a job is scheduled and are removed promptly when a job completes, preventing stale rules from consuming TCAM capacity and enabling rapid job turnover without security gaps.

## Category

- **Domain:** Network Security
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| ACL entries per switch | Minimum of 16,000 in hardware TCAM |
| IPv4 ACE consumption | 1 TCAM entry per IPv4 ACE |
| IPv6 ACE consumption | 2 TCAM entries per IPv6 ACE |
| Dynamic provisioning | ACL rules applied within 5 seconds of job scheduling |
| Dynamic removal | ACL rules removed within 5 seconds of job completion |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates 16,000+ hardware TCAM entries per switch with dynamic ACL provisioning and removal within 5 seconds via API. Both IPv4 and IPv6 ACLs are enforced at line rate.
2. **Partial Compliance:** Vendor provides 16,000+ TCAM entries but dynamic provisioning exceeds 5 seconds, or ACL lifecycle management requires manual intervention rather than API-driven automation.
3. **Non-Compliance:** Vendor hardware supports fewer than 16,000 ACL entries, or per-job ACL provisioning is not supported, or ACL enforcement relies on software processing.

## Dependencies

- REQ-TRN-SEC-005

## References

- `research/topics/network-security-zero-trust.md`
- `research/topics/multi-tenant-gpu-networking.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
