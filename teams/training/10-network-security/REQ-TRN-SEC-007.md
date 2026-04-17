# Requirement: REQ-TRN-SEC-007

## Title

Security Event Logging for Training Operations

## Requirement Statement

The network infrastructure **SHALL** export security event logs from all network switches and DPUs to a centralized SIEM platform, supporting a peak ingestion rate of at least 500,000 events per second, with log entries correlated to training job identifiers where applicable.

## Rationale

Training clusters must detect security anomalies that could compromise long-running jobs, such as unauthorized access to gradient traffic or checkpoint data exfiltration. At 20,000-node scale, correlating security events with specific training job identifiers is essential for rapid root-cause analysis — operators need to determine whether a security event affected a particular training run and whether that job's outputs remain trustworthy. Without job-correlated security logging, incident investigation requires manual cross-referencing across thousands of devices, delaying containment.

## Category

- **Domain:** Network Security
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Peak ingestion rate | Minimum of 500,000 events per second |
| Log delivery latency | 30 seconds or less from event occurrence to SIEM availability |
| Job correlation | Security events tagged with training job identifier where applicable |
| Log sources | All network switches, DPUs, and management infrastructure devices |
| Retention | Minimum of 90 days online, 1 year archived |

## Compliance Criteria

Describe how a vendor response will be evaluated:


1. **Full Compliance:** Vendor demonstrates centralized security event export at 500,000+ EPS peak with 30-second or less delivery latency. Security events include training job identifier metadata where the event is associated with job-specific traffic. All device types export logs.
2. **Partial Compliance:** Vendor exports security logs at the required rate but without training job correlation, or delivery latency exceeds 30 seconds, or DPU security events are not included.
3. **Non-Compliance:** Vendor does not support centralized security event export, or relies on device-local log storage only.

## Dependencies

- REQ-TRN-SEC-004
- REQ-TRN-SEC-005

## References

- RFC 5424 (The Syslog Protocol)
- NIST SP 800-92 (Guide to Computer Security Log Management)
- NIST SP 800-53 Rev. 5 (AU-6 (Audit Record Review, Analysis, and Reporting))
- `research/topics/network-security-zero-trust.md`

---

*Author: Jesus*  
*Team: Training*  
*Date Created: 2026-04-06*  
*Last Updated: 2026-04-06*  
*Status: Draft*
