# Requirement: REQ-TRN-HA-013

## Title

Out-of-Band Management Availability During Network Impairment

## Requirement Statement

Out-of-band management for training infrastructure **SHALL** remain available during production network impairment events, with the OOB network physically or logically separated from the production data plane and having no single point of failure for its own connectivity.

## Rationale

When the production data plane is impaired — due to a failure, misconfiguration, or congestion event — operators must be able to access network devices to diagnose and remediate the issue. If management access depends on the same network that is impaired, operators are locked out during the events that most require their intervention. A physically or logically separate out-of-band management network ensures that device access, console connectivity, and basic diagnostics remain available regardless of production network state.

## Category

- **Domain:** High Availability
- **Priority:** Critical
- **Applicability:** Both (Inferencing and Training)

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Separation method | Out-of-band management network physically or logically separated from the production data plane |
| Availability during failure | Management access confirmed available during single link, switch, and spine failure scenarios |
| Management access methods | Console (serial), SSH via OOB network, and BMC/IPMI via OOB network |
| OOB network redundancy | Out-of-band management network SHALL have no single point of failure for its own connectivity |

## Compliance Criteria

Describe how a vendor response will be evaluated:

1. **Full Compliance:** Out-of-band management is physically or logically separated from the production network; management access is verified during link, switch, and spine failure scenarios; console, SSH, and BMC access are available via the OOB network; the OOB network itself has no single point of failure.
2. **Partial Compliance:** OOB management exists but shares some infrastructure with the production network, or OOB redundancy is not fully implemented.
3. **Non-Compliance:** Management access depends on the production data plane, or management access is lost during production network failure events.

## Dependencies

- REQ-TRN-HA-011

## References

- TIA-942 — Telecommunications Infrastructure Standard for Data Centers
- `research/topics/oob-management.md`
- `research/topics/high-availability-convergence.md`

---

*Author: Claude Code Draft*
*Team: Training*
*Date Created: 2026-04-14*
*Last Updated: 2026-04-14*
*Status: Draft*
