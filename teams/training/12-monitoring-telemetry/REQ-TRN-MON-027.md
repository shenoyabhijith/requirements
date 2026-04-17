# Requirement: REQ-TRN-MON-027

## Title

Rapid Fault Isolation for Training Degradation

## Requirement Statement

The monitoring design **SHALL** support rapid fault isolation when training degradation is caused by facility, network, or environmental factors, with root-cause identification achievable within 15 minutes using correlated telemetry from all infrastructure domains.

## Rationale

When a distributed training job slows or stalls, every minute of delay wastes GPU compute time across thousands of devices. A 15-minute root-cause identification target ensures operators can distinguish between network congestion, power delivery issues, cooling failures, and application-level problems quickly enough to minimize lost compute cycles and job completion time impact.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Root-cause identification target | 15 minutes or less from degradation detection |
| Correlation scope | Network, power, cooling, and environmental telemetry domains |
| Fault isolation granularity | Individual device, link, port, rack, or facility component |
| Diagnostic workflow support | Guided or automated drill-down from symptom to root cause |
| Event timeline | Unified timeline showing events across all infrastructure domains with sub-second alignment |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates a correlated monitoring workflow that enables root-cause identification within 15 minutes across network, power, cooling, and environmental domains, with a unified event timeline and drill-down capability to individual components.
2. **Partial Compliance:** Vendor provides correlated views across some domains but root-cause identification requires manual cross-referencing between separate tools, or the 15-minute target cannot be consistently met.
3. **Non-Compliance:** Vendor monitoring tools operate in silos with no correlation capability, or root-cause identification routinely exceeds 30 minutes.

## Dependencies

- REQ-TRN-MON-023
- REQ-TRN-MON-028

## References

- RFC 9232 (Network Telemetry Framework)
- `research/topics/streaming-telemetry.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*  
*Team: Training*  
*Date Created: 2026-04-16*  
*Last Updated: 2026-04-16*  
*Status: Draft*
