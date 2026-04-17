# Requirement: REQ-INF-OOB-004

## Title

OOB Management Network Availability

## Requirement Statement

The out-of-band management network **SHALL** achieve a minimum availability of 99.99% (no more than 52.6 minutes of unplanned downtime per year), using a redundant leaf-spine topology with dual-homed management switches and no single point of failure in the management path.

## Rationale

Inferencing clusters provide always-on serving and require continuous management access for monitoring, incident response, and automated remediation. Management network downtime directly delays fault detection and recovery actions, extending inference service outages. A 99.99% availability target with redundant paths ensures that operators can reach any node's BMC, console, or management interface even during individual switch or link failures in the management fabric.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Availability target | 99.99% (maximum 52.6 minutes unplanned downtime per year) |
| Topology | Redundant leaf-spine management fabric |
| Redundancy | Dual-homed management switches; no single point of failure |
| Failover time | Management path failover within 5 seconds of link or switch failure |
| Coverage | 100% of management endpoints reachable via redundant paths |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor design shows a redundant management leaf-spine topology with dual-homed switches, no single point of failure, and a documented 99.99% availability target. Vendor demonstrates management path failover within 5 seconds during simulated link or switch failure.
2. **Partial Compliance:** Vendor provides some management redundancy but with single points of failure in the aggregation tier, or failover time exceeds 5 seconds, or availability target is below 99.99%.
3. **Non-Compliance:** Vendor design uses a single-tier or non-redundant management topology, or management access is lost during any single switch or link failure.

## Dependencies

- REQ-INF-OOB-001

## References

- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
