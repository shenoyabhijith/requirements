# Requirement: REQ-TRN-EXT-008
## Title
External Interface Physical Layer Diversity
## Requirement Statement
External uplink connectivity **SHALL** be delivered over at least two physically diverse fiber paths with no shared conduit, splice point, or optical amplifier between the cluster facility and the upstream provider hand-off point.
## Rationale
Physical layer failures such as fiber cuts are among the leading causes of extended network outages in data center environments. Logical redundancy implemented over physically co-routed fiber provides no protection against common-mode infrastructure failures. Physical path diversity eliminates this failure mode at the external connectivity layer and is a prerequisite for the failover guarantees stated in REQ-TRN-EXT-001.
## Category
- **Domain:** External Connectivity
- **Priority:** Critical
- **Applicability:** Training
## Technical Parameters
| Parameter | Specification |
|-----------|--------------|
| Minimum diverse physical paths | ≥ 2 fully independent routes |
| Shared infrastructure prohibition | No shared conduit, splice enclosure, or optical amplifier |
| Documentation requirement | Vendor-supplied route diversity attestation with path diagrams |
| Audit right | Customer may request physical inspection or third-party audit |
## Compliance Criteria
1. **Full Compliance:** Two or more fully diverse physical fiber paths with documented route separation, vendor attestation, and audit rights granted.
2. **Partial Compliance:** Diverse paths exist but share at least one passive infrastructure element such as a splice enclosure or conduit segment.
3. **Non-Compliance:** Only a single physical path exists, or physical path diversity cannot be documented or attested.
## Dependencies
- REQ-TRN-EXT-001 (External Network Uplink Redundancy)
## References
- TIA-942 (Telecommunications Infrastructure Standard for Data Centers)
- OCP Open Rack Standards (data center fabric external connectivity)

---
*Author: Qasim Cheema*
*Team: Training*
*Date Created: 2026-04-09*
*Last Updated: 2026-04-11*
*Status: Final*
