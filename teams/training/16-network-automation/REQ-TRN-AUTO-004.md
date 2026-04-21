# Requirement: REQ-TRN-AUTO-004

## Title

Staged Rollout with Bounded Blast Radius and Health-Gated Progression

## Requirement Statement

The network automation platform **SHALL** support staged configuration rollouts that limit concurrent changes to an operator-defined wave size not exceeding 10% of the fabric tier being modified, and **SHALL** automatically halt progression to the next wave when health indicators (interface errors, BGP session flaps, PFC storm counters, or job-completion metrics) exceed operator-defined thresholds during the in-progress wave.

## Rationale

A single bad push applied simultaneously to every spine switch can end every in-flight training job at 20,000-GPU scale, so bounded blast radius is not optional for the training fabric. Health-gated progression ensures that when a change does expose a latent defect, the damage is contained to the first wave rather than the full fleet. The 10% cap per tier is a conservative upper bound that keeps the worst-case impact to a minority of the fabric while still allowing reasonably fast rollout times.

## Category

- **Domain:** Network Automation
- **Priority:** Critical
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Maximum wave size | 10% or less of switches in the fabric tier being modified |
| Health indicators | Interface error counters, BGP session state, PFC storm counters, and job-completion metrics |
| Progression gate | Automatic halt when any indicator exceeds operator-defined threshold within the wave window |
| Wave windowing | Operator-configurable dwell time between waves; minimum 5 minutes |
| Scope | 100% of routine multi-device changes applied via the automation platform |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates a rollout pipeline that enforces a wave cap of 10% per tier, consumes the specified health indicators, and automatically halts progression on threshold breach within the wave window.
2. **Partial Compliance:** Vendor provides staged rollouts but lacks automatic health-gated halt, consumes only a subset of the required health indicators, or allows waves exceeding 10% of a tier by default.
3. **Non-Compliance:** Vendor applies multi-device changes in a single undifferentiated wave with no health-gated progression.

## Dependencies

- REQ-TRN-AUTO-002
- REQ-TRN-AUTO-003

## References

- RFC 6241 (NETCONF)
- OpenConfig gNMI Specification
- RFC 9232 (Network Telemetry Framework)
- `research/topics/network-automation-intent.md`
- `research/topics/streaming-telemetry.md`

---

*Author: Dave Perez*
*Team: Training*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
