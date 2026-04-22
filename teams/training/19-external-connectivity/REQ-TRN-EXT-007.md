# Requirement: REQ-TRN-EXT-007
## Title
Quality of Service Traffic Classification
## Requirement Statement
The external network **SHALL** implement DSCP-based QoS classification on all external-facing interfaces to prioritize training data ingestion traffic (EF PHB, DSCP 46) over best-effort management traffic, guaranteeing ingestion flows receive no less than 80% of available link capacity under congestion.
## Rationale
At scale, management, telemetry, and out-of-band control traffic share external interfaces with high-volume data ingestion flows. Without traffic classification, bursty management traffic can compete with ingestion during transient congestion events, introducing packet loss on the critical data path and undermining the loss rate target defined in REQ-TRN-EXT-004. DSCP marking and per-hop behavior enforcement must be applied at the ingestion path entry point and honored at all downstream hops.
## Category
- **Domain:** External Connectivity
- **Priority:** High
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Ingestion traffic marking | DSCP EF (46) — Expedited Forwarding PHB |
| Management traffic marking | DSCP CS0 (0) — Best Effort |
| Enforcement scope | All external-facing interfaces on ingestion path |
| Minimum ingestion bandwidth guarantee | ≥ 80% of link capacity under full congestion |
| Verification method | Traffic injection test with competing best-effort flows |
## Compliance Criteria
1. **Full Compliance:** DSCP EF marking enforced end-to-end on all external interfaces, ingestion traffic receives ≥ 80% of link capacity under full congestion, verified by test.
2. **Partial Compliance:** DSCP marking is present but bandwidth guarantee is below 80%, or enforcement is absent on one or more external interfaces.
3. **Non-Compliance:** No QoS classification is implemented on external interfaces.
## Dependencies
- REQ-TRN-EXT-004 (High-Throughput Dataset Ingestion Bandwidth)
## References
- IETF RFC 2474 (Definition of the Differentiated Services Field)
- IETF RFC 3246 (An Expedited Forwarding PHB)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-08*
*Last Updated: 2026-04-11*
*Status: Final*

---
