# Requirement: REQ-INF-IP-005

## Title

IPv6 Policy for Inference External Endpoints

## Requirement Statement

The addressing plan **SHALL** define an IPv6 policy for inference external-facing endpoints, supporting dual-stack (IPv4 and IPv6) on all client-facing load balancers and API gateways.

## Rationale

Inference API clients increasingly connect over IPv6 — cloud providers, mobile networks, and enterprise environments are transitioning to IPv6-primary connectivity. If inference endpoints only support IPv4, clients requiring IPv6 cannot reach the service without translation, adding latency and complexity. Dual-stack on external-facing endpoints ensures compatibility with both IPv4 and IPv6 clients while the backend fabric may remain IPv4-only for RDMA transport compatibility.

## Category

- **Domain:** IP Addressing
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Dual-stack scope | All client-facing load balancers and API gateways |
| IPv6 address allocation | Dedicated /48 or larger from provider-assigned or provider-independent space |
| Backend compatibility | Backend RDMA fabric MAY remain IPv4-only; IPv6 required only on external-facing interfaces |
| DNS integration | AAAA records published for all inference service endpoints alongside A records |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** All client-facing load balancers and gateways support dual-stack; dedicated IPv6 allocation is provisioned; DNS publishes both A and AAAA records for inference endpoints.
2. **Partial Compliance:** Dual-stack is supported on some but not all external endpoints, or DNS AAAA records are missing for some services.
3. **Non-Compliance:** No IPv6 support on external inference endpoints, or IPv6 connectivity requires translation.

## Dependencies

- REQ-INF-IP-001
- REQ-TRN-IP-008

## References

- RFC 4291 — IP Version 6 Addressing Architecture
- RFC 8200 — Internet Protocol, Version 6 (IPv6)
- `research/topics/ip-addressing-scale.md`

---

*Author: Claude Code Draft*
*Team: Inferencing*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
