# Requirement: REQ-TRN-OOB-004

## Title

OOB Management Network Availability

## Requirement Statement

The out-of-band management network **SHALL** achieve a minimum availability of 99.99% (no more than 52.6 minutes of unplanned downtime per year), operating independently of the training fabric state, with a redundant management leaf-spine topology and no single point of failure.

## Rationale

Training jobs run for days or weeks, and management access is critical for detecting and recovering from node failures without aborting entire training runs. If the management network is unavailable when a training node fails, operators cannot power-cycle the node, collect diagnostic logs, or initiate replacement — extending job completion time and wasting GPU hours. A 99.99% availability target with redundant, independent management paths ensures continuous operational control of the training cluster.

## Category

- **Domain:** Out-of-Band Management
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Availability target | 99.99% (maximum 52.6 minutes unplanned downtime per year) |
| Topology | Redundant leaf-spine management fabric, independent of training fabric |
| Redundancy | Dual-homed management switches; no single point of failure |
| Failover time | Management path failover within 5 seconds of link or switch failure |
| Independence | Management network fully operational during complete training fabric outage |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor design shows a redundant management leaf-spine topology independent of the training fabric, with dual-homed switches, no single point of failure, and a documented 99.99% availability target. Management path failover demonstrated within 5 seconds.
2. **Partial Compliance:** Vendor provides some redundancy but shares infrastructure with the training fabric, or failover exceeds 5 seconds, or availability target is below 99.99%.
3. **Non-Compliance:** Vendor uses a non-redundant management topology, or management availability depends on training fabric state.

## Dependencies

- REQ-TRN-OOB-001

## References

- `research/topics/oob-management.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
