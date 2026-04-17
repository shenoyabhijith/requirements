# Requirement: REQ-INF-RT-007

## Title

Prefix Filtering and Route Security for Inference Endpoints

## Requirement Statement

The routing architecture **SHALL** enforce prefix filtering on all BGP sessions advertising inference service endpoints, permitting only documented and approved prefixes with maximum prefix limits configured per session.

## Rationale

Inference service VIPs and anycast addresses are advertised into the routing domain to attract client traffic. Without prefix filtering, a misconfigured device or compromised node could advertise unauthorized prefixes, hijacking inference traffic or creating routing loops. Prefix filtering at every BGP session boundary ensures that only approved prefixes are accepted and propagated, and maximum prefix limits protect against route leaks that could destabilize the routing table and disrupt all inference services.

## Category

- **Domain:** Routing Protocols
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Prefix filter enforcement | Inbound and outbound prefix filters on 100% of BGP sessions advertising inference endpoints |
| Approved prefix list | Documented list of authorized prefixes per session, version-controlled |
| Maximum prefix limit | Configured per session; session torn down or alert generated if limit exceeded |
| Default behavior | Prefixes not explicitly permitted are denied |
| Update process | Prefix list changes require review and approval before deployment |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Prefix filters enforced inbound and outbound on 100% of inference BGP sessions; authorized prefixes documented and version-controlled; max-prefix limits configured; unapproved prefixes denied by default.
2. **Partial Compliance:** Prefix filters exist but are not applied on all sessions, or max-prefix limits are not configured, or the prefix list is not version-controlled.
3. **Non-Compliance:** No prefix filtering on inference BGP sessions, or all prefixes are accepted without filtering.

## Dependencies

- REQ-INF-RT-004
- REQ-TRN-RT-011
- REQ-TRN-RT-012

## References

- RFC 7454 — BGP Operations and Security
- RFC 7938 — Use of BGP in Large-Scale Data Centers
- `research/topics/bgp-fabric-routing.md`
- `research/topics/network-security-zero-trust.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
