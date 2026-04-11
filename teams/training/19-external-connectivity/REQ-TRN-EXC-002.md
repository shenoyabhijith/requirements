# Requirement: REQ-TRN-EXC-002

## Title

Telemetry Export for External Interfaces

## Requirement Statement

The system shall export real‑time telemetry for all external‑facing ports at intervals of 5 seconds or less.

## Rationale

Your document specifies:
“e.g., 5 seconds or less”

Training workloads require rapid detection of congestion and packet loss.

## Category

External Connectivity — Critical

## Technical Parameters

Telemetry interval ≤5 seconds

100% port coverage

Metrics: queue occupancy, ECN marks, packet discards, interface utilization
“queue occupancy, ECN marks, packet discards, and interface utilization”


## Compliance Criteria

Describe how a vendor response will be evaluated:

Full: All metrics, all ports, ≤5 seconds

Partial: Some metrics or >5 seconds

Non‑Compliance: Manual polling or missing metrics

## Dependencies

Telemetry architecture

## References
OpenConfig, IETF streaming telemetry





*Author: Qasim Cheema *Team: Training *Date Created: 2026-4-8 *Last Updated: 2026-4-11 *Status: Final

