# Requirement: REQ-TRN-LB-003

## Title

Redundant Load Balancer Deployment

## Requirement Statement

The load balancing solution **SHALL** support redundant deployment with no single point of failure.

## Rationale

Load balancers sit in the critical path of all north-south application traffic. A single load balancer failure would cause a complete service outage for all clients and systems depending on the services behind it. In a data center supporting 20,000 GPUs, the blast radius of such an outage is severe — affecting model-serving endpoints, orchestration APIs, and data-ingestion pipelines. Redundant deployment ensures that the failure of any single load balancer component does not interrupt service availability.

## Category

- **Domain:** Load Balancing
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Redundancy model | Active-active or active-standby pair at minimum |
| Single point of failure | None permitted in the load balancing path |
| Failover time | Service restoration within 1 second of component failure |
| Independent failure domains | Redundant load balancer instances located in separate physical chassis or fault domains |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Vendor deploys load balancers in a redundant configuration (active-active or active-standby) with no single point of failure; failover completes within 1 second; redundant instances reside in separate physical chassis or fault domains.
2. **Partial Compliance:** Vendor supports redundant deployment but failover exceeds 1 second, or redundant instances share a common failure domain (same chassis, same power feed).
3. **Non-Compliance:** Vendor deploys a single load balancer instance with no redundancy, or the design contains an identified single point of failure in the load balancing path.

## Dependencies

- REQ-TRN-LB-001

## References

- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-13*
*Last Updated: 2026-04-13*
*Status: Draft*
