# Requirement: REQ-INF-AUTO-004

## Title

Model-Driven Management Interface with OpenConfig YANG Support

## Requirement Statement

All leaf and spine switches in the backend inference fabric **SHALL** expose configuration and operational state through gNMI (Get, Set, and Subscribe operations) using the OpenConfig YANG data models for interfaces, quality of service, BGP, and access control lists, with 100% of routine fabric configuration operations expressible through these vendor-neutral models.

## Rationale

Vendor-neutral automation is required so the inference operations plane can survive a partial switch-vendor swap without rewriting the orchestration platform, and proprietary command-line automation locks the project into a single vendor release cadence and syntax. gNMI with OpenConfig models also provides push-style streaming of operational state, which scales to thousands of ports far better than per-device SNMP polling. Requiring coverage for the specific subsystems that inference traffic depends on ensures the automation platform can fully manage the production fabric, not just a subset of its configuration surface.

## Category

- **Domain:** Network Automation
- **Priority:** High
- **Applicability:** Inferencing

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Management protocol | gNMI (Get, Set, Subscribe) over gRPC with TLS |
| Data models | OpenConfig YANG models for interfaces, quality of service, BGP, and access control lists |
| Configuration coverage | 100% of routine fabric configuration operations expressible via OpenConfig models |
| Streaming telemetry | Subscribe operation supported with operator-configurable sampling interval |
| Switch coverage | 100% of leaf and spine switches in the backend inference fabric |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates configuration of interfaces, quality of service policies, BGP peers, and access control lists on leaf and spine switches exclusively through gNMI with OpenConfig YANG models, and supports Subscribe streaming for operational state.
2. **Partial Compliance:** Vendor supports gNMI but only for a subset of the required subsystems, or requires vendor-specific YANG extensions to cover routine operations.
3. **Non-Compliance:** Vendor relies on command-line scripting or proprietary management protocols for routine configuration; gNMI and OpenConfig are absent or advertised but not functional.

## Dependencies

- None

## References

- OpenConfig gNMI Specification
- RFC 7950 (YANG 1.1)
- RFC 8641 (YANG notification subscriptions)
- OpenConfig public YANG models
- `research/topics/network-automation-intent.md`

---

*Author: Dave Perez*
*Team: Inferencing*
*Date Created: 2026-04-20*
*Last Updated: 2026-04-20*
*Status: Draft*
