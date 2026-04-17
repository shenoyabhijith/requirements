# Requirement: REQ-INF-SEC-007

## Title

Centralized Security Event Logging and SIEM Integration

## Requirement Statement

The network infrastructure **SHALL** export security event logs from all network switches and DPUs to a centralized SIEM platform, supporting a peak ingestion rate of at least 500,000 events per second with a maximum log delivery latency of 30 seconds from event occurrence to SIEM availability.

## Rationale

Inferencing clusters serving multiple tenants must detect and respond to security incidents rapidly to prevent lateral movement and data exfiltration. At 20,000-node scale, network devices generate hundreds of thousands of security events per second during incidents. Without centralized, near-real-time log aggregation, security teams cannot correlate events across the fabric to identify attack patterns, and incident response time increases proportionally, risking extended exposure of tenant workloads and model data.

## Category

- **Domain:** Network Security
- **Priority:** Critical
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Peak ingestion rate | Minimum of 500,000 events per second |
| Log delivery latency | 30 seconds or less from event occurrence to SIEM availability |
| Log sources | All network switches, DPUs, and management infrastructure devices |
| Log format | Structured syslog (RFC 5424) or equivalent machine-parseable format |
| Retention | Minimum of 90 days online, 1 year archived |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates centralized security event log export from all network devices to a SIEM platform at 500,000+ EPS peak with log delivery latency at or below 30 seconds. Logs are in structured, machine-parseable format with 90-day online retention.
2. **Partial Compliance:** Vendor exports security logs but peak ingestion capacity is below 500,000 EPS, or log delivery latency exceeds 30 seconds, or some device types (e.g., DPUs) are not included as log sources.
3. **Non-Compliance:** Vendor does not support centralized security event log export, or relies on device-local log storage only.

## Dependencies

- REQ-INF-SEC-004

## References

- RFC 5424 — The Syslog Protocol
- NIST SP 800-92 — Guide to Computer Security Log Management
- NIST SP 800-53 Rev. 5 — AU-6 (Audit Record Review, Analysis, and Reporting)
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Inferencing*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
