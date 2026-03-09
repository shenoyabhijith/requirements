# Requirement Examples

Use these examples to calibrate what “good” looks like and to spot common mistakes
before you commit.

## Good Example: Monitoring and Telemetry

```md
# Requirement: REQ-TRN-MON-002

## Title

Streaming Congestion Telemetry for Training Fabric Operations

## Requirement Statement

The training network infrastructure **SHALL** export streaming telemetry for queue depth, ECN marking rate, link utilization, and packet discard events at intervals of 5 seconds or less for every spine switch, leaf switch, and GPU-facing port.

## Rationale

Large-scale distributed training degrades quickly when congestion is detected only after job completion time has already increased. The operations team needs near-real-time visibility into per-port and per-queue behavior so it can correlate network conditions with GPU utilization and collective-operation performance.

## Category

- **Domain:** Monitoring and Telemetry
- **Priority:** High
- **Applicability:** Training

## Technical Parameters

| Parameter | Specification |
|-----------|--------------|
| Telemetry export interval | 5 seconds maximum |
| Required metrics | Queue depth, ECN marks, discards, utilization |
| Port coverage | 100% of GPU-facing, leaf, and spine ports |
| Data retention | Minimum 30 days online |

## Compliance Criteria

1. **Full Compliance:** Vendor demonstrates streaming export of all required metrics for all required ports at 5-second intervals or faster, with 30 days or more of searchable retention.
2. **Partial Compliance:** Vendor exports all required metrics but at intervals above 5 seconds and no more than 30 seconds, or retains less than 30 days of searchable history.
3. **Non-Compliance:** Vendor cannot export the required metrics for all required ports, or relies only on manual polling or device-local logs.

## Dependencies

- REQ-TRN-CG-001
- REQ-TRN-PERF-001

## References

- IETF RFC 8632
- OpenConfig telemetry models
- OCP operational telemetry guidance

---

*Author: Example Only*
*Team: Training*
*Date Created: 2026-03-08*
*Last Updated: 2026-03-08*
*Status: Draft*
```

Why it works:

- one clear, atomic requirement
- explicit thresholds and coverage
- rationale tied to AI workload behavior
- testable compliance criteria

## Good Example: Out-of-Band Management

```md
# Requirement: REQ-INF-OOB-001

## Title

Physically Separate Out-of-Band Management Network

## Requirement Statement

The network infrastructure **SHALL** provide a physically separate out-of-band management network for switch management interfaces, console access, and baseboard management controllers, with no dependency on the production data fabric for routine administrative access.
```

Why it works:

- clear subject and action
- vendor-neutral language
- scope belongs cleanly to one category
- easy to expand into measurable compliance criteria

## Bad Example

```md
# Requirement: REQ-INF-SF-999

## Title

Best Switches

## Requirement Statement

The network should use Arista 7800R4 or Cisco Nexus and have high bandwidth, low latency, good load balancing, and strong security.

## Rationale

This will be better.
```

Problems:

- `should` is not being used as a deliberate RFC 2119 keyword
- vendor and product names appear in the requirement statement
- multiple requirements are combined into one sentence
- no measurable thresholds
- rationale is too weak to justify the requirement
- missing most required sections

## How to Repair the Bad Example

1. Split the statement into separate requirements for switching fabric, load balancing, and security
2. Replace vendor names with capabilities
3. Add quantitative thresholds with units
4. Add measurable compliance criteria
5. Rewrite the rationale so it explains workload impact

## Fast Self-Check

Before you commit, ask:

- Can a vendor answer this requirement without guessing?
- Could I test compliance objectively?
- Does the statement contain exactly one requirement?
- Did I describe the capability instead of the product?
