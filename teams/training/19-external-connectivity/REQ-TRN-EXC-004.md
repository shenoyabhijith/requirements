# Requirement: REQ-TRN-EXC-004.md

## Title

High‑Throughput Dataset Ingestion

## Requirement Statement

The external network shall support continuous dataset ingestion at ≥3 Tbps for training workloads.

## Rationale

Training‑heavy workloads require large dataset movement.
“Training-heavy workload: 0.5–2 Tbps mixed ingress/egress”

A 20k‑GPU cluster requires higher sustained rates.

## Category

Training — Critical

## Technical Parameters

≥3 Tbps sustained ingestion

Loss <0.01%

ECN‑enabled congestion control

## Compliance Criteria

Full: Meets throughput and loss targets

Partial: Throughput <3 Tbps

Non‑Compliance: Cannot sustain ingestion

## Dependencies

Storage pipeline

## References

OCP data center fabrics

---

*Author: [Student Name, e.g., Jane Smith]*  
*Team: [Inferencing | Training; e.g., Inferencing]*  
*Date Created: [YYYY-MM-DD, e.g., 2026-03-09]*  
*Last Updated: [YYYY-MM-DD, e.g., 2026-03-09]*  
*Status: [Draft | Review | Final; e.g., Draft]*
