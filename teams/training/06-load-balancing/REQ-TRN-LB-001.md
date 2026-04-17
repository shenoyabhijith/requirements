# Requirement: REQ-TRN-LB-001

## Title

North-South Application Traffic Load Balancing

## Requirement Statement

The data center network **SHALL** provide load balancing for north-south application traffic where applications or services are presented to users, systems, or external consumers.

## Rationale

GPU compute clusters expose inferencing APIs, training dashboards, model registries, and data-ingestion endpoints to external consumers and internal orchestration systems. Without dedicated load balancing for north-south traffic, individual GPU compute nodes or front-end service instances become single points of failure, and traffic distribution is uncontrolled. Proper load balancing ensures that client-facing services remain available, responsive, and evenly utilized, protecting both user experience and GPU utilization.

## Category

- **Domain:** Load Balancing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Traffic direction | North-south (client-to-service and service-to-client) |
| Service types supported | HTTP/HTTPS APIs, model-serving endpoints, management interfaces, data-ingestion services |
| Minimum concurrent connections | 100,000 per load balancer instance |
| Throughput capacity | Minimum 100 Gbps aggregate per load balancer cluster |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor provides a load balancing solution that distributes north-south application traffic across backend service instances with documented support for at least 100,000 concurrent connections and 100 Gbps aggregate throughput per load balancer cluster.
2. **Partial Compliance:** Vendor provides north-south load balancing but does not meet one or more of the capacity thresholds, or the solution supports only a subset of the required service types.
3. **Non-Compliance:** Vendor does not provide a load balancing solution for north-south application traffic, or all north-south traffic is directed to individual backend nodes without distribution.

## Dependencies

- None

## References

- RFC 7230 — Hypertext Transfer Protocol (HTTP/1.1): Message Syntax and Routing
- RFC 9110 — HTTP Semantics
- `research/topics/external-connectivity-dci.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
