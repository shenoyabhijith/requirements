# Requirement: REQ-TRN-EXC-001.md

## Title

North–South External Bandwidth Capacity

## Requirement Statement

The external network shall provide a minimum of 5 Tbps sustained and 10 Tbps burst north–south bandwidth to support continuous AI training data ingestion and model synchronization.

## Rationale

Your document states that hyperscale GPU clusters require 1–10+ Tbps of external bandwidth.
“Hyperscale AI Data Center GPUs: 10,000–100,000+ External bandwidth: 1–10+ Tbps”

A 20,000‑GPU training cluster requires high‑volume dataset ingestion and multi‑region synchronization.

## Category

Domain: External Connectivity
Priority: Critical
Applicability: Training

## Technical Parameters

Minimum 5 Tbps sustained throughput

10 Tbps burst capacity

Scalable to 20+ Tbps

Sub‑millisecond metro latency

## Compliance Criteria

Describe how a vendor response will be evaluated:

Full: Demonstrated ability to sustain 5 Tbps and burst to 10 Tbps

Partial: Sustained <5 Tbps or burst <10 Tbps

Non‑Compliance: Cannot meet minimum throughput

## Dependencies

REQ‑INF‑CG‑001

## References

IETF, OCP, OpenConfig telemetry models

---

*Author: Qasim Cheema 
*Team: Training 
*Date Created: 2026-4-8
*Last Updated: 2026-4-11
*Status: Final
